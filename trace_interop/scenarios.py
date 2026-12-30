"""Small scenario overlays on the pinned Hive simulator; no production node access."""
import json
import subprocess

from .rules import mapping, unavailable_state

READINESS = r'''package main
import (
 "context"
 "fmt"
 "net"
 "time"
 "github.com/ethereum/hive/hivesim"
)
// Hive observes port 8545; the authenticated Engine endpoint may open later.
func waitInteropEngine(t *hivesim.T, c *hivesim.Client) {
 for deadline:=time.Now().Add(30*time.Second); time.Now().Before(deadline); {
  conn,err:=net.DialTimeout("tcp",net.JoinHostPort(c.IP.String(),"8551"),time.Second)
  if err==nil {conn.Close();return}
  time.Sleep(100*time.Millisecond)
 }
 t.Fatal("Engine endpoint did not become ready")
}
// An accepted forkchoice can precede publication to the ordinary RPC cache.
func waitInteropHead(t *hivesim.T,c *hivesim.Client,want string) {
 var last string
 for deadline:=time.Now().Add(30*time.Second);time.Now().Before(deadline); {
  ctx,cancel:=context.WithTimeout(context.Background(),2*time.Second)
  var head struct { Hash string `json:"hash"` }
  err:=c.RPC().CallContext(ctx,&head,"eth_getBlockByNumber","latest",false)
  cancel()
  if err==nil && head.Hash==want {return}
  if err==nil {last=head.Hash} else {last=err.Error()}
  time.Sleep(100*time.Millisecond)
 }
 t.Fatal(fmt.Sprintf("canonical RPC head did not become %s (last observed %s)",want,last))
}
'''

TRANSPORT = r'''package main
import (
 "encoding/json"
 "errors"
 "fmt"
 "io"
 "net"
 "net/http"
 "strings"
 "github.com/ethereum/hive/hivesim"
)
// A response whose status line arrived and whose body then failed records what had arrived, so a capture
// tells a response the client aborted from one that never began or that the simulator stopped waiting for.
func readInteropBody(resp *http.Response) ([]byte, error) {
 body,err:=io.ReadAll(resp.Body)
 if err==nil {return body,nil}
 var timeout net.Error
 if errors.As(err,&timeout) && timeout.Timeout() {
  return nil,fmt.Errorf("response timed out after status %d and %d body bytes %q: %v",resp.StatusCode,len(body),body,err)
 }
 return nil,fmt.Errorf("response aborted after status %d and %d body bytes %q: %v",resp.StatusCode,len(body),body,err)
}
// The test log is read back by line, so a body with a line break is logged as one JSON string: all of it is captured.
func logInteropResponse(t *hivesim.T, resp string) {
 if !strings.ContainsAny(resp,"\r\n") {t.Log("<< ",resp);return}
 quoted,_:=json.Marshal(resp)
 t.Log("<<quoted ",string(quoted))
}
'''

REORG = r'''package main
import (
 "context"
 "encoding/json"
 "fmt"
 "io"
 "net"
 "net/http"
 "net/http/httptrace"
 "os"
 "regexp"
 "strings"
 "time"
 "github.com/ethereum/hive/hivesim"
)
type interopRequest struct { Method string `json:"method"`; Params []any `json:"params"` }
func runInteropScenario(t *hivesim.T, c *hivesim.Client) bool {
 data,err:=os.ReadFile("tests/reorg.json")
 if os.IsNotExist(err) { return false }; if err!=nil { t.Fatal(err) }
 var plan struct { Payloads, Original []interopRequest; Switch, Restore interopRequest; Moving bool }
 if err:=json.Unmarshal(data,&plan);err!=nil { t.Fatal(err) }
 phase:=func(name string) {
  for _,test:=range loadTests(t,"tests/interop/"+name,regexp.MustCompile(".*")) {
   test:=test
   t.Run(hivesim.TestSpec{Name:fmt.Sprintf("interop/%s/%s (%s)",name,test.name,c.Type),Run:func(t *hivesim.T){if err:=runTest(t,c,&test);err!=nil {t.Fatal(err)}}})
  }
 }
 submit:=func(payloads []interopRequest) {
  for _,req:=range payloads {
   var reply map[string]any
   err:=c.EngineAPI().Call(&reply,req.Method,req.Params...)
   t.Logf("interop Engine %s: reply=%v error=%v",req.Method,reply,err)
   if err!=nil || reply["status"]=="INVALID" { t.Fatal("alternate payload rejected",err,reply) }
  }
 }
 move:=func(ctx context.Context, req interopRequest) {
  for i:=0;i<150;i++ {
   var reply struct { PayloadStatus struct { Status string `json:"status"` } `json:"payloadStatus"` }
   err:=c.EngineAPI().CallContext(ctx,&reply,req.Method,req.Params...)
   if err!=nil { t.Fatal(err) }
   if reply.PayloadStatus.Status=="VALID" { t.Logf("interop forkchoice accepted: %v",req.Params); waitInteropHead(t,c,req.Params[0].(map[string]any)["headBlockHash"].(string)); return }
   if reply.PayloadStatus.Status=="INVALID" {t.Fatal("forkchoice invalid")}
   time.Sleep(200*time.Millisecond)
  }
  t.Fatal("forkchoice timed out")
 }
 // Start forkchoice only once the HTTP request is on the wire. Record a
 // common monotonic clock so even a very fast reply cannot fake an overlap.
 cross:=func(name string, update interopRequest) {
  if !plan.Moving { move(context.Background(),update);return }
  tests:=loadTests(t,"tests/interop/moving",regexp.MustCompile("^"+name+"$"))
  if len(tests)!=1 {t.Fatal("missing moving-head request",name)}
  raw:=tests[0].messages[0].data
  t.Run(hivesim.TestSpec{Name:fmt.Sprintf("interop/moving/%s (%s)",name,c.Type),Run:func(test *hivesim.T){
   test.Log(">> ",raw)
   req,err:=http.NewRequest("POST","http://"+net.JoinHostPort(c.IP.String(),"8545"),strings.NewReader(raw))
   if err!=nil {test.Fatal(err)}
   req.Header.Set("Content-Type","application/json")
   epoch:=time.Now()
   now:=func()int64{return time.Since(epoch).Nanoseconds()}
   sent:=make(chan int64,1)
   hook:=&httptrace.ClientTrace{WroteRequest:func(info httptrace.WroteRequestInfo){ if info.Err==nil {sent<-now()} }}
   req=req.WithContext(httptrace.WithClientTrace(req.Context(),hook))
   type outcome struct{body []byte;err error;done int64}
   reply:=make(chan outcome,1)
   go func(){
    resp,err:=(&http.Client{Timeout:10*time.Second}).Do(req)
    var body []byte
    if err==nil {defer resp.Body.Close();body,err=io.ReadAll(resp.Body)}
    reply<-outcome{body,err,now()}
   }()
   var written int64
   select {case written=<-sent: case <-time.After(10*time.Second):test.Fatal("request was not written")}
   // Record the first successful Engine write, not the time we scheduled it.
   updates:=make(chan int64,1)
   engineHook:=&httptrace.ClientTrace{WroteRequest:func(info httptrace.WroteRequestInfo){
    if info.Err==nil {select {case updates<-now():default:}}
   }}
   // If forkchoice fails or its head never becomes visible, keep the actual
   // HTTP reply. A zero visibility time cannot establish a successful switch.
   var visible int64
   defer func(){
    answer:=<-reply
    var start int64
    select {case start=<-updates:default:}
    test.Logf("interop overlap ns: %d %d %d %d",written,start,answer.done,visible)
    if answer.err!=nil {test.Fatal(answer.err)}
    logInteropResponse(test,strings.TrimSpace(string(answer.body)))
   }()
   move(httptrace.WithClientTrace(context.Background(),engineHook),update)
   visible=now()
  }})
 }
 phase("_control"); phase("before")
 submit(plan.Payloads); cross("switch",plan.Switch); phase("after")
 submit(plan.Original); cross("restore",plan.Restore); phase("restored")
 return true
}
'''

ORDERED = r'''package main
import (
 "encoding/json"
 "fmt"
 "os"
 "regexp"
 "github.com/ethereum/hive/hivesim"
)
func runInteropOrdered(t *hivesim.T, c *hivesim.Client) {
 data,err:=os.ReadFile("tests/ordered.json"); if err!=nil {t.Fatal(err)}
 var phases []string
 if err:=json.Unmarshal(data,&phases);err!=nil {t.Fatal(err)}
 // Each Run completes before the next request starts, even when the deliberate
 // capture placeholder fails. Never schedule these phases with RunParallel.
 for _,phase:=range phases {
  for _,test:=range loadTests(t,"tests/interop/"+phase,regexp.MustCompile(".*")) {
   test:=test
   t.Run(hivesim.TestSpec{Name:fmt.Sprintf("interop/%s/%s (%s)",phase,test.name,c.Type),Run:func(t *hivesim.T){if err:=runTest(t,c,&test);err!=nil {t.Fatal(err)}}})
  }
 }
}
'''


def ordered_cases(corpus):
    """Validate phase coverage before selecting an indivisible ordered scenario."""
    phases = corpus['scenario_phases']
    if (not phases or len(set(phases)) != len(phases)
            or any(not isinstance(p,str) or not p or '/' in p or p in ['.','..','_control'] for p in phases)):
        raise ValueError('invalid ordered scenario phases')
    used = {c['name'].split('/')[0] for c in corpus['cases'] if '/' in c['name']}
    if used != set(phases) or any('/' not in c['name'] for c in corpus['cases']):
        raise ValueError('ordered scenario phases must cover every case')
    return corpus['cases']


PRUNE = '''# Prune only the disposable imported test database, retaining headers/receipts.
cat > /trace-prune.toml <<'CONFIG'
[prune]
block_interval = 1
minimum_pruning_distance = 0
[prune.segments]
account_history = { before = 44 }
storage_history = { before = 44 }
CONFIG
$reth prune --datadir "$DATADIR" --chain /genesis.json --config /trace-prune.toml || exit 1
FLAGS="$FLAGS --config /trace-prune.toml"

'''
PRUNE_BESU = '''# Serve state for the newest blocks only, retaining headers/receipts.
FLAGS="$FLAGS --bonsai-limit-trie-logs-enabled=false --bonsai-historical-block-limit=5"

'''

PRUNE_ERIGON = '''# Narrow the imported database's state history window, retaining blocks and receipts.
FLAGS="$FLAGS --prune.distance=4 --prune.receipts.distance=keep-all"

'''

PRUNE_NETHERMIND = '''# Keep state only for the newest blocks of the disposable imported test database.
jq '.FlatDb = {EnableLongFinality: false, MaxReorgDepth: 4, MinReorgDepth: 2, CompactSize: 2, CompactionOffset: 0}' /configs/test.json > /configs/pruned.json
mv /configs/pruned.json /configs/test.json

'''

# Launch script, insertion point and snippet of each client with a verified pruning adapter, and the state read
# whose refusal proves the old state is gone. Besu answers an old nonce with zero and refuses only the proof,
# which Reth refuses for any block outside its proof window, pruned or not.
PRUNED = {'reth': ('clients/reth/reth.sh', '# Launch the main client.', PRUNE, 'old-nonce'),
          'besu': ('clients/besu/besu.sh', '# Start Besu.', PRUNE_BESU, 'old-proof'),
          'erigon': ('clients/erigon/erigon.sh', '# Launch the main client.', PRUNE_ERIGON, 'old-nonce'),
          'nethermind': ('clients/nethermind/nethermind.sh', 'echo "test.json"', PRUNE_NETHERMIND, 'old-nonce')}

# Only the long chain extends past the 128 recent blocks kept by Geth and Nimbus.
# Nimbus finalizes block 3 here. Its usual four-block batches leave the base at genesis.
LONG_HISTORY = PRUNED | {
    'go-ethereum': ('clients/go-ethereum/geth.sh', '$geth $FLAGS import /chain.rlp',
                    'FLAGS="$FLAGS --gcmode=full --history.state=2"\n    ', 'old-nonce'),
    'nimbus-el': ('clients/nimbus-el/nimbus.sh', '--debug-dynamic-batch-size:true',
                  '--debug-dynamic-batch-size:false --debug-persist-batch-size:1', 'old-nonce'),
}


def prepare(hive, corpus, name, clients, head_hash):
    sim=hive/'simulators/ethereum/rpc-compat'
    # Only restore files this adapter owns inside our dedicated dependency checkout.
    for relative in ['simulators/ethereum/rpc-compat/main.go','clients/go-ethereum/geth.sh','clients/nimbus-el/nimbus.sh',*(adapter[0] for adapter in PRUNED.values())]:
        original=subprocess.check_output(['git','show','HEAD:'+relative],cwd=hive)
        (hive/relative).write_bytes(original)
    if any(c['client']=='go-ethereum' for c in clients.values()):
        p=hive/'clients/go-ethereum/geth.sh';text=p.read_text()
        needle='admin,debug,eth,miner'
        if text.count(needle)!=2:raise ValueError('pinned Geth API flags changed')
        p.write_text(text.replace(needle,'admin,debug,trace,eth,miner'))
    if any(c['client']=='nimbus-el' for c in clients.values()):
        p=hive/'clients/nimbus-el/nimbus.sh';text=p.read_text()
        needle='-api:eth,debug,admin'
        if text.count(needle)!=2:raise ValueError('pinned Nimbus API flags changed')
        p.write_text(text.replace(needle,needle+',trace'))
    (sim/'interop_scenario.go').unlink(missing_ok=True)
    (sim/'interop_readiness.go').write_text(READINESS)
    p=sim/'main.go';text=p.read_text();needle='sendForkchoiceUpdated(t, c)'
    if text.count(needle)!=1:raise ValueError('pinned Hive readiness insertion point changed')
    ready = 'waitInteropEngine(t, c)\n\t\t\t'+needle+'\n\t\t\twaitInteropHead(t, c, '+json.dumps(head_hash)+')'
    p.write_text(text.replace(needle,ready))
    (sim/'interop_transport.go').write_text(TRANSPORT)
    text=p.read_text();needle='return io.ReadAll(resp.Body)'
    if text.count(needle)!=1:raise ValueError('pinned Hive response read changed')
    p.write_text(text.replace(needle,'return readInteropBody(resp)'))
    text=p.read_text();needle='t.Log("<< ", resp)'
    if text.count(needle)!=1:raise ValueError('pinned Hive response log changed')
    p.write_text(text.replace(needle,'logInteropResponse(t, resp)'))
    if name in ['reorg','reorg-safe','reinclude']:
        # A complete scenario is small; case-level selection still needs all phase controls.
        (sim/'tests/reorg.json').write_text(json.dumps(corpus['plan'])+'\n')
        if 'initial_fcu' in corpus:
            (sim/'tests/headfcu.json').write_text(json.dumps(corpus['initial_fcu'])+'\n')
        p=sim/'main.go';text=p.read_text();needle=ready
        if text.count(needle)!=1:raise ValueError('pinned Hive scenario insertion point changed')
        p.write_text(text.replace(needle,needle+'\n\t\t\tif runInteropScenario(t, c) { return }'))
        (sim/'interop_scenario.go').write_text(REORG)
    else:
        text=p.read_text()
        if corpus.get('scenario_phases'):
            ordered_cases(corpus)
            (sim/'tests/ordered.json').write_text(json.dumps(['_control']+corpus['scenario_phases'])+'\n')
            (sim/'interop_scenario.go').write_text(ORDERED)
            text=p.read_text();needle='runAllTests(t, c, c.Type)'
            if text.count(needle)!=1:raise ValueError('pinned Hive ordered insertion point changed')
            p.write_text(text.replace(needle,'runInteropOrdered(t, c)'))
        elif last := [c['name'] for c in corpus.get('cases', []) if c.get('run_last')]:
            # Keep a transport interruption from hiding unrelated observations.
            # The same order applies to every client. Never skip or retry a case.
            needle = 'tests := loadTests(t, "tests", re)'
            if text.count(needle) != 1:
                raise ValueError('pinned Hive test loader changed')
            late = ','.join(json.dumps('interop/'+name)+':true' for name in last)
            order = ('\n\tlast := map[string]bool{'+late+'}\n'
                     '\tvar early, late []rpcTest\n'
                     '\tfor _, test := range tests {\n'
                     '\t\tif last[test.name] { late = append(late, test) } else { early = append(early, test) }\n'
                     '\t}\n\ttests = append(early, late...)')
            p.write_text(text.replace(needle, needle+order))
    if name == 'rpc-limits':
        # These flags affect only the disposable clients in this corpus. They
        # are removed by restoring the pinned scripts at the next prepare().
        for client in sorted({c['client'] for c in clients.values()} & corpus['rpc_limits'].keys()):
            limits = corpus['rpc_limits'][client]
            if client == 'reth':
                marker = '# Launch the main client.'
                replacement = f'FLAGS="$FLAGS --rpc.gascap {int(limits["gas"])} --rpc.max-response-size {int(limits["response_mib"])}"\n{marker}'
            elif client == 'nethermind':
                marker = '/nethermind/nethermind --config /configs/test.json $LOG_FLAG'
                replacement = marker + f' --JsonRpc.GasCap {int(limits["gas"])}'
            else:
                raise ValueError(f'no RPC limits adapter for {client}')
            script = hive/f'clients/{client}/{client}.sh'
            source = script.read_text()
            if source.count(marker) != 1:
                raise ValueError(f'pinned {client} launch script changed')
            script.write_text(source.replace(marker, replacement))
    if name in ('pruned', 'pruned-long'):
        adapters = PRUNED if name == 'pruned' else LONG_HISTORY
        selected={c['client'] for c in clients.values()}
        if selected-adapters.keys():
            raise ValueError('pruned scenario needs a verified adapter; select '+', '.join(sorted(adapters))+' clients')
        for client in sorted(selected):
            script,needle,snippet,_=adapters[client]
            p=hive/script;text=p.read_text()
            if text.count(needle)!=1:raise ValueError(f'pinned {client} pruning insertion point changed')
            # Nimbus already sets the batch flag. Replace it instead of passing it twice.
            replacement = snippet if client == 'nimbus-el' else snippet + needle
            p.write_text(text.replace(needle, replacement))


def assessed_cases(captured, corpus):
    """Captured requests with the current corpus expectations for the identical request.

    Observations stay immutable; expectation fields (fee policy, models, references)
    follow the checksummed corpus, so a corrected expectation reassesses old evidence.
    A request that has since changed keeps the expectations it was captured with. A case the
    corpus has since removed is retired and not assessed; harness-added `_` cases always stay.
    """
    current = {c['name']: c for c in corpus}
    return [current[c['name']] if c['name'] in current and current[c['name']]['request'] == c['request'] else c
            for c in captured if c['name'] in current or c['name'].startswith('_')]


def verify_state(corpus_name, corpus, observations, client, kind='reth'):
    def result(name):
        observation = observations.get(name, {}).get(client, {})
        return mapping(observation.get('response')).get('result') if observation.get('status') == 'result' else None
    for case in corpus.get('cases', []):
        if case.get('expected_control') is not None and result(case['name']) != case['expected_control']:
            return False, 'Independent setup control failed or unavailable: '+case['name']
        # A control may pin only the fields it derives independently, such as receipt gas.
        fields = case.get('expected_control_fields')
        value = result(case['name']) if fields is not None else None
        if fields is not None and (not isinstance(value, dict) or any(value.get(k) != v for k, v in fields.items())):
            return False, 'Independent setup control failed or unavailable: '+case['name']
    if corpus_name == 'raw-validation':
        controls = corpus.get('controls', {})
        head = result('_control/head')
        ok = bool(controls) and all(result(name) == expected for name, expected in controls.items())
        ok = ok and isinstance(head, dict) and head.get('baseFeePerGas') == corpus['base_fee']
        return ok, 'requires independently verified nonce, balance, sender code, chain ID, base fee and marker code/storage'
    if corpus_name in ['reorg','reorg-safe','reinclude']:
        for phase,key in [('before','heads_a'),('after','heads_b'),('restored','heads_a')]:
            header=result(phase+'/head')
            if not isinstance(header,dict) or header.get('hash')!=corpus[key][-1]['hash']:
                return False, 'canonical '+phase+' head not established'
        return True, 'canonical switch and restoration verified'
    if corpus_name=='precompile-values':
        ok=(result('_control/create-nonce') == hex(corpus['sender_nonce'])
            and result('_control/target-balance') == '0x0'
            and result('_control/target-nonce') == '0x0'
            and result('_control/target-code') == '0x')
        return ok, 'requires sender nonce 133 and an empty, unfunded future creation address'
    if corpus_name in ('pruned', 'pruned-long'):
        header,receipt,latest=result('old-header'),result('old-receipt'),result('latest-call')
        valid=isinstance(header,dict) and header.get('number')=='0x2' and isinstance(receipt,dict) and isinstance(latest,dict) and latest.get('output')==corpus.get('latest_output', '0x'+f'{42:064x}')
        if corpus_name == 'pruned-long':
            valid = (valid and receipt.get('transactionHash') == corpus['old_tx'] and receipt.get('blockNumber') == '0x2'
                     and receipt.get('blockHash') == header.get('hash') and result('latest-nonce') == '0xa0')
        state=observations.get(LONG_HISTORY[kind][3],{}).get(client,{})
        error = mapping(mapping(state.get('response')).get('error'))
        refused = unavailable_state(error)
        if kind == 'go-ethereum':
            refused |= 'state not available' in str(error.get('message', '')).lower()
        if kind == 'nimbus-el':
            # Nimbus wraps the nonce diagnostic in error.data. Require a refused proof too.
            refused |= error.get('code') == -32000 and error.get('data') == 'Historical data not available'
            proof = observations.get('old-proof', {}).get(client, {})
            proof_error = mapping(mapping(proof.get('response')).get('error'))
            valid = valid and proof.get('status') == 'rpc_error' and unavailable_state(proof_error)
        valid = valid and state.get('status') == 'rpc_error' and refused
        return bool(valid), 'requires retained old header/receipt, successful latest call, and independently unavailable old state'
    return True, 'ordinary imported-chain scenario'


def verify_setup(manifest, corpus, observations, client, launches=()):
    """Require correlated controls for both imported identity and canonical RPC head."""
    if manifest.get('corpus') == 'rpc-limits' and (not corpus.get('rpc_limits') or manifest.get('rpc_limits') != corpus['rpc_limits']):
        return False, 'RPC limits were not recorded or differ from the frozen scenario'
    # A scenario that stopped at an Engine API step reports that step's error, not the
    # first control it never reached.
    for launch in launches:
        if launch.get('name') == f'client launch ({client})' and not launch.get('pass'):
            lines = [line for line in str(launch.get('log', '')).splitlines() if line.strip()]
            return False, 'Scenario setup stopped: '+(lines[-1] if lines else 'client launch failed')
    # A replica is compared block by block while it is replayed. Its state root cannot match:
    # withdrawals are credited outside their block and the EIP-2935 contract holds its own hashes.
    identity = ['number', 'hash', 'stateRoot', 'transactionsRoot', 'receiptsRoot']
    replica = manifest.get('replica', {}).get(client)
    if replica:
        from .replica import divergence
        if reason := divergence(replica):
            return False, reason
        identity.remove('stateRoot')
    requests = {c['name']: c['request'] for c in manifest['selected_cases']}
    if corpus.get('scenario_phases'):
        ordered_cases(corpus)
        if (manifest.get('scenario_phases') != corpus['scenario_phases']
                or any(requests.get(c['name']) != c['request'] for c in corpus['cases'])):
            return False, 'Ordered scenario plan or requests not established by the capture'
    head = manifest['head']
    for name, block in [('_control/head', head.get('number')), ('_control/latest', 'latest')]:
        request = requests.get(name, {})
        observation = observations.get(name, {}).get(client, {})
        response = observation.get('response')
        actual = response.get('result') if isinstance(response, dict) else None
        if (request.get('method') != 'eth_getBlockByNumber' or request.get('params') != [block, False]
                or observation.get('status') != 'result' or not isinstance(actual, dict)
                or not all(key in head and actual.get(key) == head[key] for key in identity)):
            return False, 'Valid '+name+' does not establish the frozen canonical head'
    # Legacy controls without an expected_control field still have a known height.
    for case in manifest['selected_cases']:
        if case['request']['method'] == 'eth_blockNumber':
            obs = observations.get(case['name'], {}).get(client, {})
            if obs.get('status') != 'result' or mapping(obs.get('response')).get('result') != head['number']:
                return False, 'Canonical height control failed: '+case['name']
    # Controls are the captured cases, judged by their current definition when the request is unchanged.
    cases = assessed_cases(manifest['selected_cases'], corpus.get('cases', []))
    return verify_state(manifest.get('corpus', ''), dict(corpus, cases=cases), observations, client, manifest['clients'][client]['client'])
