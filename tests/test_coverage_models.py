"""Independent counterexamples for the additional property models."""
import copy
import unittest
from pathlib import Path

from trace_interop.cli import ROOT, read, load_observations
from trace_interop.chain_model import load_chain, decode_transaction
from trace_interop.coverage import supplement
from trace_interop.execution_models import assess, balance_delta, bundle_storage, created_address, genesis_storage, traced_refund
from trace_interop.presentation import verdict
from trace_interop.vm_model import execute, differences, intrinsic, sstore_refund, UnsupportedProgram, local_invariants


class VMModelTests(unittest.TestCase):
    def test_return42_hand_calculated_steps(self):
        vm,out,reverted=execute('0x602a60005260206000f3',100)
        self.assertEqual(out,'0x'+f'{42:064x}')
        self.assertFalse(reverted)
        self.assertEqual([o['ex']['used'] for o in vm['ops']],[97,94,88,85,82,82])
        self.assertEqual([o['cost'] for o in vm['ops']],[3,3,6,3,3,0])
        self.assertEqual(vm['ops'][2]['ex']['mem'],{'off':0,'data':out})
        self.assertTrue(all(o['ex']['mem'] is None for i,o in enumerate(vm['ops']) if i!=2))

    def test_memory_reads_report_the_loaded_range(self):
        vm,_,_=execute('0x60405100',100)
        self.assertEqual(vm['ops'][1]['cost'],12)  # 3 + three words of expansion.
        self.assertEqual(vm['ops'][1]['ex']['push'],['0x0'])
        self.assertEqual(vm['ops'][1]['ex']['mem'],{'off':0x40,'data':'0x'+'00'*32})
        self.assertFalse(local_invariants(vm))
        for mem in [None,{'off':0,'data':'0x'+'00'*32},{'off':0x40,'data':'0x'+'01'*32}]:
            bad=copy.deepcopy(vm);bad['ops'][1]['ex']['mem']=mem
            self.assertTrue(local_invariants(bad),mem)

    def test_state_gas_moves_the_reservoir_and_the_execution_balance_together(self):
        def step(pc, name, cost, used, push=(), **extra):
            ex = {'used': used, 'push': list(push), 'mem': None, 'store': None}
            ex.update({k: v for k, v in extra.items() if k in ('store', 'stateUsed')})
            return {'pc': pc, 'op': name, 'cost': cost, 'ex': ex, 'sub': None,
                    **({'stateGasCost': extra['state']} if 'state' in extra else {})}
        slot = {'key': '0x0', 'val': '0x1'}
        # A new slot costs 97920 state gas: 50000 from the reservoir, the rest from the execution balance.
        spilled = {'code': '0x600160005500', 'ops': [
            step(0, 'PUSH1', 3, 199997, ['0x1'], stateUsed=50000), step(2, 'PUSH1', 3, 199994, ['0x0'], stateUsed=50000),
            step(4, 'SSTORE', 12100, 199994-12100-47920, state=97920, store=slot), step(5, 'STOP', 0, 139974)]}
        self.assertFalse(local_invariants(spilled))
        # Clearing it in the same frame refills what was spilled, then the reservoir.
        cleared = {'code': '0x60016000556000600055', 'ops': spilled['ops'][:3]+[
            step(5, 'PUSH1', 3, 139971, ['0x0']), step(7, 'PUSH1', 3, 139968, ['0x0']),
            step(9, 'SSTORE', 100, 139968-100+47920, state=-97920, stateUsed=50000, store={'key': '0x0', 'val': '0x0'})]}
        self.assertFalse(local_invariants(cleared))
        for change in [lambda v: v['ops'][2].pop('stateGasCost'), lambda v: v['ops'][2]['ex'].update(used=199994-12100),
                       lambda v: v['ops'][1]['ex'].pop('stateUsed')]:
            bad = copy.deepcopy(spilled); change(bad)
            self.assertIn('operation 2 post-step gas does not deduct this operation cost', local_invariants(bad))

    def test_overlap_and_zero_length_copy(self):
        vm,out,_=execute('0x602a6000526020600060015e60406000f3',1000)
        self.assertEqual(bytes.fromhex(out[2:])[31:33],b'\x00\x2a')
        self.assertEqual(vm['ops'][6]['ex']['mem']['off'],1)
        vm,_,_=execute('0x600060ff60ff5e00',100)
        self.assertEqual(vm['ops'][3]['cost'],3)
        self.assertIsNone(vm['ops'][3]['ex']['mem'])

    def test_reject_unsupported_instead_of_using_response_as_oracle(self):
        for code in ['0x600054','0xf1','0xfe']:
            with self.assertRaises(UnsupportedProgram):execute(code,100000)

    def test_mutations_of_all_step_properties_are_detected(self):
        expected,_,_=execute('0x602a60005260206000f3',100)
        for key,value in [('used',94),('push',['0x0']),('mem',{'off':1,'data':'0x2a'}),('store',{'key':'0x0','val':'0x1'})]:
            actual=copy.deepcopy(expected)
            actual['ops'][0]['ex'][key]=value
            self.assertTrue(differences(actual,expected),key)
        actual=copy.deepcopy(expected);actual['ops'].pop()
        self.assertTrue(differences(actual,expected))
        actual=copy.deepcopy(expected);actual['ops'][0]['op']='STOP'
        self.assertTrue(differences(actual,expected))
        actual=copy.deepcopy(expected);actual['ops'][0]['ex']['push']=['0x002a']
        self.assertFalse(differences(actual,expected))  # H21 owns quantity encoding.

    def test_prague_intrinsic_is_not_the_calldata_floor(self):
        self.assertEqual(intrinsic('0x0001'),21020)
        self.assertEqual(intrinsic('0x0001',True),53022)

    def test_nested_trace_mutation_is_detected(self):
        vm,_,_=execute('0x600100',100)
        vm['ops'][0]['sub']=copy.deepcopy(vm)
        vm['ops'][0]['sub']['ops'][0]['ex']['push']=['0x2']
        self.assertTrue(local_invariants(vm))
        self.assertTrue(local_invariants({'code':'0x600100','ops':[]}))

    def test_dup_reports_affected_stack_and_no_synthetic_stop(self):
        vm,_,_=execute('0x60018000',100)
        self.assertEqual(vm['ops'][1]['ex']['push'],['0x1','0x1'])
        self.assertFalse(local_invariants(vm))
        vm['code']='0x600180'  # Running off the end is not an operation.
        self.assertTrue(local_invariants(vm))
        vm['ops'].pop()
        self.assertFalse(local_invariants(vm))

    def call_frame(self, child_ops, used, mem=None, retlen=0x20, child_code='0x60006000', value=0, target=0x44, push='0x1', budget=10000):
        # PUSH1 retlen PUSH1 0 PUSH1 0 PUSH1 0 PUSH1 value PUSH1 target GAS CALL STOP
        code='0x60'+f'{retlen:02x}'+'6000'*3+f'60{value:02x}60{target:02x}'+'5af100'
        ex=lambda used,push,mem=None:{'used':used,'push':push,'mem':mem,'store':None}
        pushes=[hex(retlen),'0x0','0x0','0x0',hex(value),hex(target)]
        ops=[{'pc':2*i,'cost':3,'ex':ex(budget-3*(i+1),[v]),'sub':None} for i,v in enumerate(pushes)]
        ops.append({'pc':12,'cost':2,'ex':ex(budget-20,[hex(budget-20)]),'sub':None})
        child={'code':child_code,'ops':child_ops} if child_ops is not None else None
        ops.append({'pc':13,'cost':2600+900,'ex':ex(used,[push],mem),'sub':child})
        return {'code':code,'ops':ops}

    def test_call_gas_returns_child_leftover_and_mem_is_the_output_window_or_copied_bytes(self):
        window={'off':0,'data':'0x'+'00'*32}
        child=[{'pc':0,'cost':3,'ex':{'used':897,'push':['0x0'],'mem':None,'store':None},'sub':None},
               {'pc':2,'cost':3,'ex':{'used':894,'push':['0x0'],'mem':None,'store':None},'sub':None}]
        # The child falls off its code end normally and returns 894 unused gas.
        self.assertFalse(local_invariants(self.call_frame(child,9980-3500+894,window)))
        self.assertTrue(local_invariants(self.call_frame(child,9980-3500,window)))
        # It returned no data, so the copied bytes are empty: null is the other valid choice.
        self.assertFalse(local_invariants(self.call_frame(child,9980-3500+894,None)))
        for mem in [{'off':0,'data':'0x'},{'off':0,'data':'0x'+'00'*2},{'off':1,'data':'0x'+'00'*32}]:
            self.assertTrue(local_invariants(self.call_frame(child,9980-3500+894,mem)),mem)
        self.assertFalse(local_invariants(self.call_frame(child,9980-3500+894,None,retlen=0)))
        self.assertTrue(local_invariants(self.call_frame(child,9980-3500+894,window,retlen=0)))
        # A halted child returns nothing.
        halted=copy.deepcopy(child);halted[-1]['ex']=None
        self.assertFalse(local_invariants(self.call_frame(halted,9980-3500,window)))
        self.assertFalse(local_invariants(self.call_frame(halted,9980-3500,None)))

    def test_call_mem_follows_the_bytes_the_child_returned(self):
        # The child RETURNs two bytes: PUSH1 2 PUSH1 0 RETURN, window 32 (Parity, Erigon) or copied 2 (Besu, revm).
        child=[{'pc':0,'cost':3,'ex':{'used':897,'push':['0x2'],'mem':None,'store':None},'sub':None},
               {'pc':2,'cost':3,'ex':{'used':894,'push':['0x0'],'mem':None,'store':None},'sub':None},
               {'pc':4,'cost':3,'ex':{'used':891,'push':[],'mem':None,'store':None},'sub':None}]
        frame=lambda mem,retlen=0x20:self.call_frame(child,9980-3500+891,mem,retlen,child_code='0x60026000f3')
        for mem in [{'off':0,'data':'0x'+'00'*32},{'off':0,'data':'0xffee'}]:
            self.assertFalse(local_invariants(frame(mem)),mem)
        for mem in [None,{'off':0,'data':'0xff'},{'off':0,'data':'0x'+'00'*3}]:
            self.assertTrue(local_invariants(frame(mem)),mem)
        # A one-byte window copies one byte either way.
        self.assertFalse(local_invariants(frame({'off':0,'data':'0xff'},retlen=1)))
        self.assertTrue(local_invariants(frame(None,retlen=1)))

    def test_precompile_return_length_is_not_reconstructable(self):
        # A precompile frame runs no instruction, so any prefix of the window is a possible copy.
        for mem in [None,{'off':0,'data':'0x'+'00'*32},{'off':0,'data':'0x'+'00'*4}]:
            self.assertFalse(local_invariants(self.call_frame([],9980-3500,mem,child_code='0x',target=4)),mem)
        # Code-free non-precompile targets return nothing.
        self.assertTrue(local_invariants(self.call_frame([],9980-3500,{'off':0,'data':'0x'+'00'*4},child_code='0x')))

    def test_frameless_call_cost_includes_forwarded_gas(self):
        # A value CALL that fails its balance precheck with 246452 gas left, as in probes-prague/precheck-call-value:
        # 2600 cold + 9000 value, then 63/64 of the remaining gas forwarded.
        def frame(cost,used,push='0x0',sub=None,target=0x44):
            vm=self.call_frame(None,used,None,value=1,target=target,push=push,budget=246472)
            vm['ops'][-1].update(cost=cost,sub=sub)
            return vm
        # Parity, Erigon, Reth, Nethermind and the Geth draft: cost 11600 + 231183 forwarded; the
        # forwarded gas and the 2300 stipend come back at once.
        self.assertFalse(local_invariants(frame(242783,237152)))
        # Besu: the net cost only.
        self.assertIn('operation 7 entered no child frame, but its cost does not include the gas it forwarded',
                      local_invariants(frame(9300,237152)))
        # A fabricated sub that ran nothing is judged the same way.
        self.assertTrue(local_invariants(frame(9300,237152,sub={'code':'0x','ops':[]})))
        # A call that entered a frame, or targets a precompile, is not a precheck failure.
        self.assertFalse(local_invariants(frame(9300,237152,push='0x1')))
        self.assertFalse(local_invariants(frame(9300,237152,target=4)))

    def test_frameless_create_cost_includes_forwarded_gas(self):
        # PUSH1 0 PUSH1 0 PUSH1 1 CREATE STOP, as in probes-prague/precheck-create-value: previous 246479.
        def vm(cost,used):
            ex=lambda used,push:{'used':used,'push':push,'mem':None,'store':None}
            ops=[{'pc':2*i,'cost':3,'ex':ex(246488-3*(i+1),[v]),'sub':None} for i,v in enumerate(['0x0','0x0','0x1'])]
            ops.append({'pc':6,'cost':cost,'ex':ex(used,['0x0']),'sub':None})
            return {'code':'0x600060006001f000','ops':ops}
        self.assertFalse(local_invariants(vm(32000+214479-214479//64,246479-32000)))
        self.assertTrue(local_invariants(vm(32000,246479-32000)))
        # An address collision consumes the forwarded gas instead of returning it.
        self.assertFalse(local_invariants(vm(32000+214479-214479//64,246479-32000-214479+214479//64)))

    def test_halted_operation_cost_is_not_asserted(self):
        # An operation that halted exceptionally has ex null; its cost is implementation-defined.
        vm,_,_=execute('0x6001600201',100)
        vm['ops'].append({'pc':5,'cost':35184775266310,'ex':None,'sub':None})
        vm['code']='0x600160020151'
        self.assertFalse(local_invariants(vm))
        vm['ops'][-1]['cost']=3
        self.assertFalse(local_invariants(vm))

    def test_subtraces_only_on_calls_and_creations(self):
        vm,_,_=execute('0x600100',100)
        vm['ops'][0]['sub']={'code':'0x','ops':[]}
        self.assertIn('operation 0 has a subtrace but entered no child frame',local_invariants(vm))

    def test_difficulty_mnemonic_alias_is_not_a_semantic_mismatch(self):
        vm,_,_=execute('0x4400',100,environment={'PREVRANDAO':0})
        vm['ops'][0]['op']='DIFFICULTY'
        self.assertFalse(local_invariants(vm))


class RefundModelTests(unittest.TestCase):
    def test_sstore_refund_follows_eip_2200_and_3529(self):
        for original, current, value, change in [(5, 5, 0, 4800), (0, 0, 1, 0), (5, 5, 5, 0), (5, 0, 5, -2000),
                                                   (0, 1, 0, 19900), (5, 6, 0, 4800), (5, 6, 5, 2800), (5, 0, 7, -4800)]:
            self.assertEqual(sstore_refund(original, current, value), change, (original, current, value))

    def test_bundle_items_carry_their_writes_into_the_next_items_original_values(self):
        target = '0x'+'44'*20
        code = '0x600035600055'  # SSTORE(0, calldata word 0)
        context = {'_codes': {target: code}, '_alloc': {target: {'code': code}}, '_blocks': {}}
        call = lambda word: {'sender': '0x'+'11'*20, 'to': target, 'value': 0, 'data': '0x'+f'{word:064x}', 'gas': 100000,
                             'price_cap': 0, 'tip_cap': 0, 'authorizations': [], 'nonce': 0}
        args = (context, {'number': 1}, 'trace_callMany')
        self.assertEqual(bundle_storage(*args, [], call(1), {target: code}, {target}, {}), {})
        self.assertEqual(bundle_storage(*args, [call(7)], call(0), {target: code}, {target}, {}), {0: 7})
        # A fixture transaction that targets the account leaves its storage unknown.
        context['_blocks'] = {'0x1': {'number': 1, 'transactions': [dict(call(1), to=target, data='0x', hash='0x01')]}}
        self.assertIsNone(genesis_storage(context, target))

    def test_vmtrace_refund_places_writes_and_discards_failed_frames(self):
        root, child = '0x'+'aa'*20, '0x'+'bb'*20
        clear = {'code': '0x600060055500', 'ops': [{'pc': 4, 'cost': 2900, 'ex': {'used': 0, 'push': [], 'mem': None,
                                                                                   'store': {'key': '0x5', 'val': '0x0'}}, 'sub': None}]}
        def tree(failed):
            vm = {'code': '0x6000600060006000600073'+child[2:]+'5af1', 'ops': [{'pc': 32, 'cost': 100, 'ex': {'used': 0, 'push': ['0x0' if failed else '0x1'], 'mem': None, 'store': None}, 'sub': clear}]}
            frames = [{'type': 'call', 'traceAddress': [], 'action': {'callType': 'call', 'to': root}},
                      dict({'type': 'call', 'traceAddress': [0], 'action': {'callType': 'call', 'to': child}}, **({'error': 'Reverted'} if failed else {}))]
            return vm, frames
        diff = {child: {'storage': {'0x'+'05'.rjust(64, '0'): {'*': {'from': '0x5', 'to': '0x0'}}}}}
        codes = {child: clear['code']}
        self.assertEqual(traced_refund(*tree(False), diff, codes), 4800)
        self.assertEqual(traced_refund(*tree(True), {}, codes), 0)
        # A vmTrace frame that matches no call frame is not placed.
        self.assertIsNone(traced_refund(*tree(False), diff, {child: '0x00'}))

    def test_vmtrace_refund_of_the_frozen_call_tree_is_zero(self):
        import json

        from trace_interop.cli import load_observations
        run = ROOT/'evidence/2026-10-04/eval/initial'
        observations = load_observations(run)
        alloc = read(ROOT/'fixtures/chains/initial/genesis.json')['alloc']
        codes = {'0x'+a.removeprefix('0x').lower(): v.get('code', '0x') for a, v in alloc.items()}
        result = lambda name: json.loads(observations[name]['erigon_development']['raw_response'])['result']
        self.assertEqual(traced_refund(result('call-tree-vmTrace-priced')['vmTrace'], result('call-tree-trace-priced')['trace'],
                                       result('call-tree-stateDiff-priced')['stateDiff'], codes), 0)


class CallGasTwinTests(unittest.TestCase):
    def test_declared_h20_assesses_both_gas7400_twins_alike(self):
        # a/call-gas7400 sends the request repeat/call-gas7400 does; declared under H20, it catches
        # Nethermind's 7400 to 9700 CALLDATACOPY cost rewrite the same way.
        from trace_interop.report import run_context
        from trace_interop.rules import evaluate
        clients = ['nethermind_development', 'nethermind_release', 'reth_development', 'erigon_development']
        verdicts = {}
        for corpus in ['a', 'repeat']:
            folder = ROOT/'evidence/2026-09-26/anvil'/corpus
            observations = load_observations(folder)
            context = run_context(ROOT, read(folder/'manifest.json'))
            case = dict(next(c for c in context['cases'] if c['name'] == 'call-gas7400'), context=context)
            for client in clients:
                peers = {name: builds.get(client, {}) for name, builds in observations.items()}
                checks = supplement(case, peers['call-gas7400'], peers, evaluate(case, peers['call-gas7400'], peers), ['H20'])
                verdicts[corpus, client] = sorted(c['status'] for c in checks if c['topic'] == 'H20')
        for client in clients:
            self.assertEqual(verdicts['a', client], verdicts['repeat', client], client)
            self.assertEqual(set(verdicts['a', client]), {'change_needed' if client.startswith('nethermind') else 'matches'}, client)


class ChainModelTests(unittest.TestCase):
    def test_complete_replay_inventory_and_recovered_authorization(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        self.assertEqual(blocks['0x30']['hash'],read(ROOT/'fixtures/chains/initial/headblock.json')['hash'])
        txs=blocks['0x2']['transactions']
        self.assertEqual(len(txs),5)  # The old txinfo index listed only two.
        auth=txs[3]['authorizations'][0]
        info=read(ROOT/'fixtures/corpora/initial.json')['txinfo']['tx-eip7702']
        self.assertEqual(txs[3]['hash'],info['authorizeTx'])
        self.assertEqual(auth['authority'],info['account'])
        self.assertEqual(auth['address'],info['proxyAddr'])

    def test_authorization_replay_cannot_omit_or_change_delegation(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        tx=blocks['0x2']['transactions'][3]
        authority=tx['authorizations'][0]['authority']
        target=tx['authorizations'][0]['address']
        corpus=read(ROOT/'fixtures/chains/initial/genesis.json')
        context={'_blocks':blocks,'_alloc':{'0x'+a:v for a,v in corpus['alloc'].items()},
                 '_codes':{'0x'+a:v.get('code','0x') for a,v in corpus['alloc'].items()},
                 '_chain_id':corpus['config']['chainId']}
        case={'name':'replay','context':context,'request':{'method':'trace_replayTransaction','params':[tx['hash'],['stateDiff']]}}
        nonce={'*':{'from':'0x0','to':'0x1'}}
        for change,expected in [({'*':{'from':'0x','to':'0xef0100'+target[2:]}},'matches'),('=','change_needed'),(None,'change_needed')]:
            result={'stateDiff':{authority:{'code':change,'nonce':nonce}}}
            checks=assess(case,{'status':'result','response':{'result':result}},{},{'H18'})
            self.assertEqual([c['status'] for c in checks],[expected])

    def test_authorizations_fold_per_authority_and_skip_invalid_tuples(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        genesis=read(ROOT/'fixtures/chains/initial/genesis.json')
        original=blocks['0x2']['transactions'][3]
        auth=original['authorizations'][0]
        absent='0x'+'ab'*20
        def replay(authorizations, diff):
            tx=dict(original,authorizations=authorizations)
            chain=dict(blocks,**{'0x2':dict(blocks['0x2'],transactions=blocks['0x2']['transactions'][:3]+[tx])})
            context={'_blocks':chain,'_alloc':{'0x'+a:v for a,v in genesis['alloc'].items()},
                     '_codes':{'0x'+a:v.get('code','0x') for a,v in genesis['alloc'].items()},
                     '_chain_id':genesis['config']['chainId']}
            case={'name':'replay','context':context,'request':{'method':'trace_replayTransaction','params':[tx['hash'],['stateDiff']]}}
            return [c['status'] for c in assess(case,{'status':'result','response':{'result':{'stateDiff':diff}}},{},{'H18'})]
        second=dict(auth,address='0x'+'00'*19+'05',nonce=1)
        delegated=lambda a:'0xef0100'+a[2:]
        # Two tuples from one authority: the net diff ends at the second target, nonce +2.
        net={auth['authority']:{'code':{'*':{'from':'0x','to':delegated(second['address'])}},'nonce':{'*':{'from':'0x0','to':'0x2'}}}}
        self.assertEqual(replay([auth,second],net),['matches'])
        # A stale nonce or foreign chain id skips the tuple; the authority is unchanged.
        for invalid in [dict(auth,nonce=1),dict(auth,chain_id=1)]:
            self.assertEqual(replay([invalid],{}),['matches'])
            self.assertEqual(replay([invalid],{auth['authority']:{'code':{'*':{'from':'0x','to':delegated(auth['address'])}}}}),['change_needed'])
        # An absent authority is born with creation markers.
        born=dict(auth,authority=absent)
        self.assertEqual(replay([born],{absent:{'code':{'+':delegated(auth['address'])},'nonce':{'+':'0x1'}}}),['matches'])
        self.assertEqual(replay([born],{absent:{'code':{'*':{'from':'0x','to':delegated(auth['address'])}},'nonce':{'*':{'from':'0x0','to':'0x1'}}}}),['change_needed'])

    def test_a_tuple_with_an_invalid_signature_is_skipped_and_the_transaction_runs(self):
        import rlp
        from eth_hash.auto import keccak
        from eth_keys import keys

        from trace_interop.chain_model import SECP256K1N
        from trace_interop.execution_models import authorize
        def tuple_by(key, high_s=False):
            fields=[1,b'\x22'*20,0]
            signature=keys.PrivateKey(key.to_bytes(32,'big')).sign_msg_hash(keccak(b'\x05'+rlp.encode(fields)))
            v,r,s=signature.vrs
            return fields+([1-v,r,SECP256K1N-s] if high_s else [v,r,s])
        sender=keys.PrivateKey((1).to_bytes(32,'big'))
        # A valid tuple, a zero signature (r = s = 0) and a recoverable high-s signature (EIP-2).
        body=[1,0,0,1,100000,b'\x11'*20,0,b'',[],[tuple_by(2),[1,b'\x22'*20,0,0,0,0],tuple_by(3,high_s=True)]]
        signature=sender.sign_msg_hash(keccak(b'\x04'+rlp.encode(body)))
        tx=decode_transaction(b'\x04'+rlp.encode(body+list(signature.vrs)))
        valid=keys.PrivateKey((2).to_bytes(32,'big')).public_key.to_canonical_address()
        self.assertEqual([a['authority'] for a in tx['authorizations']],['0x'+valid.hex(),None,None])
        self.assertEqual(tx['intrinsic_extra'],3*25000)  # Every tuple is charged, valid or not.
        codes,nonces={},{}
        self.assertEqual(authorize(tx,set(),codes,nonces,1),tx['authorizations'][:1])
        self.assertEqual(codes,{'0x'+valid.hex():'0xef0100'+'22'*20})

    def test_known_empty_execution_requires_empty_vm_object(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        tx=blocks['0x2']['transactions'][3]
        case={'name':'replay','context':{'_blocks':blocks},
              'request':{'method':'trace_replayTransaction','params':[tx['hash'],['vmTrace']]}}
        for vm,expected in [({'code':'0x','ops':[]},'matches'),(None,'change_needed')]:
            checks=assess(case,{'status':'result','response':{'result':{'vmTrace':vm}}},{},{'H19','H20'})
            self.assertEqual([c['status'] for c in checks],[expected])

    def test_empty_or_truncated_block_replay_cannot_pass(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        case={'name':'replay-block-tree','request':{'method':'trace_replayBlockTransactions','params':['0x2',['trace']]},
              'context':{'_blocks':blocks}}
        result=[{'transactionHash':t['hash']} for t in blocks['0x2']['transactions']]
        for corrupted in [[],result[:-1],list(reversed(result))]:
            checks=supplement(case,{'status':'result','response':{'result':corrupted}}, {}, [], ['H07'])
            self.assertIn('change_needed',[c['status'] for c in checks if c['topic']=='H07'])

    def test_missing_transaction_is_not_an_empty_inventory_failure(self):
        blocks=load_chain(ROOT/'fixtures/chains/initial/chain.rlp')
        case={'name':'transaction-missing','context':{'_blocks':blocks},
              'request':{'method':'trace_transaction','params':['0x'+'00'*32]}}
        checks=supplement(case,{'status':'result','response':{'result':None}},{},[{'topic':'H06','status':'matches'}],['H06'])
        self.assertEqual([c['status'] for c in checks],['matches'])

    def test_empty_reference_needs_decoded_empty_pos_block(self):
        from trace_interop.oracles import anchored_reference
        context={'cases':[{'name':'block','request':{'method':'trace_block','params':['0x2']}}],
                 '_blocks':{'0x2':{'transactions':[],'difficulty':0}}}
        peers={'block':{'status':'result','response':{'result':[]}}}
        self.assertEqual(anchored_reference(context,peers,'block'),[])
        context['_blocks']['0x2']['transactions']=[{'hash':'required'}]
        self.assertIsNone(anchored_reference(context,peers,'block'))


class DispositionTests(unittest.TestCase):
    def test_control_and_blocked_are_never_agreement(self):
        self.assertEqual(verdict([{'status':'control'}]),'Control / not applicable')
        self.assertEqual(verdict([{'status':'not_applicable'}]),'Control / not applicable')
        self.assertEqual(verdict([{'status':'blocked'}]),'Blocked')
        self.assertEqual(verdict([{'status':'matches'},{'status':'blocked'}]),'Partially assessed')

    def test_broken_wire_blocks_semantics_but_keeps_actual_failure(self):
        case={'name':'raw','request':{'method':'trace_rawTransaction','params':['0x00',['trace']]}}
        checks=supplement(case,{'status':'malformed_json'}, {}, [{'topic':'H25','status':'change_needed'}],['H13'])
        self.assertEqual([(c['topic'],c['status']) for c in checks],[('H25','change_needed'),('H13','blocked')])

    def test_balance_delta_rejects_malformed_numbers(self):
        self.assertIsNone(balance_delta({'*':{'from':'oops','to':'0x1'}}))
        self.assertEqual(balance_delta({'*':{'from':'0x10','to':'0x5'}}),-11)
        self.assertEqual(balance_delta({'+':'0x7'}),7)

    def test_existing_account_cannot_be_reported_as_new(self):
        sender='0x'+'11'*20
        case={'name':'call','request':{'method':'trace_call','params':[{'from':sender,'to':sender},['stateDiff']]},
              'context':{'_alloc':{sender:{}},'_codes':{sender:'0x'}}}
        response={'stateDiff':{sender:{'balance':{'+':'0x1'},'nonce':{'+':'0x0'},'code':{'+':'0x'}}}}
        self.assertIn('change_needed',[c['status'] for c in assess(case,{'status':'result','response':{'result':response}},{},{'H17'})])

    def test_earlier_bundle_items_create_accounts(self):
        sender='0x'+'11'*20
        created=created_address(sender,0)
        calls=[[{'from':sender,'data':'0x60016000f3'},['stateDiff']],[{'from':sender,'to':created},['stateDiff']]]
        case={'name':'call-many','context':{},'request':{'method':'trace_callMany','params':[calls,'latest']}}
        # The unfunded default sender and the created contract exist after the first item.
        second={sender:{'balance':'=','nonce':{'*':{'from':'0x1','to':'0x2'}},'code':'=','storage':{}}}
        first={sender:{'balance':{'+':'0x0'},'nonce':{'+':'0x1'},'code':{'+':'0x'},'storage':{}},
               created:{'balance':{'+':'0x0'},'nonce':{'+':'0x1'},'code':{'+':'0x00'},'storage':{}}}
        checks=assess(case,{'status':'result','response':{'result':[{'stateDiff':first},{'stateDiff':second}]}},{},{'H17'})
        self.assertEqual([c['status'] for c in checks],['matches','matches'])
        second[created]={'balance':{'+':'0x0'},'nonce':{'+':'0x1'},'code':{'+':'0x00'},'storage':{}}
        checks=assess(case,{'status':'result','response':{'result':[{'stateDiff':first},{'stateDiff':second}]}},{},{'H17'})
        self.assertEqual([c['status'] for c in checks],['matches','change_needed'])

    def test_trace_only_many_does_not_require_state_diff(self):
        call={'from':'0x'+'11'*20,'to':'0x'+'22'*20}
        case={'name':'call-many','context':{},'request':{'method':'trace_callMany','params':[[[call,['trace']]],'latest']}}
        self.assertEqual(assess(case,{'status':'result','response':{'result':[{'trace':[],'stateDiff':None}]}},{},{'H16'}),[])

    def test_missing_state_assertions_have_stable_topic_order(self):
        case={'name':'call','context':{},'request':{'method':'trace_call','params':[{},['stateDiff']]}}
        checks=assess(case,{'status':'result','response':{'result':{}}},{},{'H17','H16'})
        self.assertEqual([c['topic'] for c in checks],['H16','H17'])


class TransferModelTests(unittest.TestCase):
    def fixture(self):
        sender,target,miner=['0x'+byte*20 for byte in ['11','22','33']]
        model={'sender':sender,'target':target,'miner':miner,'balance':1_000_000,'nonce':7,'value':7,'price':2,'miner_absent':True}
        case={'name':'model-transfer','transfer_model':model,'context':{'_environment':{'BASEFEE':1}},
              'request':{'method':'trace_call','params':[{'from':sender,'to':target},['trace','stateDiff']]}}
        result={'output':'0x','trace':[],'stateDiff':{
            sender:{'balance':{'*':{'from':hex(1_000_000),'to':hex(957_993)}},'nonce':{'*':{'from':'0x7','to':'0x8'}},'code':'=','storage':{}},
            target:{'balance':{'+':'0x7'},'nonce':{'+':'0x0'},'code':{'+':'0x'},'storage':{}},
            miner:{'balance':{'+':hex(21000)},'nonce':{'+':'0x0'},'code':{'+':'0x'},'storage':{}}}}
        peers={'_control/miner-balance':{'status':'result','response':{'result':'0x0'}}}
        return case,result,peers

    def test_fee_nonce_and_existence_mutations(self):
        case,result,peers=self.fixture()
        def checks(value):return supplement(case,{'status':'result','response':{'result':value}},peers,[],[])
        self.assertTrue(all(c['status']=='matches' for c in checks(result)))
        model=case['transfer_model']
        for who,field in [('sender','balance'),('sender','nonce'),('target','balance'),('miner','balance'),('target','code'),('target','nonce')]:
            value=copy.deepcopy(result);value['stateDiff'][model[who]][field]='='
            self.assertIn('change_needed',[c['status'] for c in checks(value)],(who,field))

    def test_invalid_control_cannot_establish_accounting(self):
        case,result,peers=self.fixture()
        peers['_control/miner-balance']['status']='invalid_envelope'
        checks=supplement(case,{'status':'result','response':{'result':result}},peers,[],[])
        # A simulated transfer's accounting is H15's policy (H16 defers unsigned calls to it).
        self.assertEqual([c['status'] for c in checks if c['topic']=='H15'],['blocked'])


class AccountingTests(unittest.TestCase):
    def replay(self, corpus, name, client):
        from trace_interop.cli import CHAINS
        folder = ROOT/'evidence/2026-09-24/h15-call-compat'/corpus
        manifest, observations = read(folder/'manifest.json'), load_observations(folder)
        chain = ROOT/'fixtures/chains'/CHAINS[corpus]
        genesis = read(chain/'genesis.json')
        context = dict(read(ROOT/f'fixtures/corpora/{corpus}.json'), cases=manifest['selected_cases'],
                       _blocks=load_chain(chain/'chain.rlp'), _chain_id=genesis['config']['chainId'],
                       _alloc={'0x'+a.removeprefix('0x').lower(): v for a,v in genesis['alloc'].items()},
                       _codes={'0x'+a.removeprefix('0x').lower(): v.get('code','0x') for a,v in genesis['alloc'].items()})
        case = dict(next(c for c in manifest['selected_cases'] if c['name'] == name), context=context)
        peers = {n: clients.get(client, {}) for n, clients in observations.items()}
        return case, peers[name], peers

    def test_blob_fee_is_debited_and_burned(self):
        # Block 56 tx 0 carries one blob; every build debits 131072 wei of blob fee.
        case, observation, peers = self.replay('forks', 'replay-56', 'reth_release')
        statuses = [c['status'] for c in assess(case, observation, peers, {'H16'})]
        self.assertTrue(statuses and all(s == 'matches' for s in statuses), statuses)
        blob = observation['response']['result'][0]['stateDiff']
        sender = next(a for a in blob.values() if isinstance(a.get('nonce'), dict))
        pair = sender['balance']['*']
        pair['to'] = hex(int(pair['to'], 16)+131072)
        self.assertEqual(assess(case, observation, peers, {'H16'})[0]['status'], 'change_needed')

    def test_root_gas_fallback_allows_the_refund_bound(self):
        from trace_interop.execution_models import settled_gas
        # 100 spent gas may settle at 80..100 when a refund is possible, never below.
        self.assertEqual(settled_gas([-90*3, 90*1], 90, 80, 100, 1, 2, 0), 90)
        self.assertIsNone(settled_gas([-79*3, 79*1], 79, 80, 100, 1, 2, 0))
        self.assertIsNone(settled_gas([-90*3, 90*1], 90, 100, 100, 1, 2, 0))


class UnsignedFeeEnvironmentTests(unittest.TestCase):
    def test_zero_fee_call_models_base_fee_zero(self):
        from trace_interop.report import run_context
        folder = ROOT/'evidence/2026-09-24/adopted-stances/coverage'
        manifest = read(folder/'manifest.json')
        case = next(c for c in manifest['selected_cases'] if c['name'] == 'model-environment-free')
        observation = load_observations(folder)['model-environment-free']['go-ethereum_trace']
        checks = [c for c in assess(dict(case, context=run_context(ROOT, manifest)), observation, {}, {'H20'}) if c['topic'] == 'H20']
        self.assertTrue(checks)
        self.assertEqual({c['status'] for c in checks}, {'matches'}, checks)


class ReviewRegressionTests(unittest.TestCase):
    """Counterexamples from the review of the harness stance changes."""
    sender, miner = '0x'+'11'*20, '0x'+'22'*20

    def transfer(self, price, frm, to, received):
        """H15 for a 1-wei transfer that pays `received` to its recipient, where the fee recipient sends or receives it."""
        tip, burn = max(price-1, 0)*21000, min(price, 1)*21000
        case = {'name': 'transfer', 'context': {'_head': {'number': '0x1'}, '_blocks': {'0x1': {'number': 1, 'base_fee': 1, 'miner': self.miner, 'transactions': []}},
                                                '_alloc': {frm: {'balance': hex(10**6)}}, '_codes': {frm: '0x'}},
                'request': {'method': 'trace_call', 'params': [{'from': frm, 'to': to, 'gas': '0x5208', 'gasPrice': hex(price), 'value': '0x1'}, ['trace', 'stateDiff'], 'latest']}}
        if to == self.miner:  # The fee recipient receives the value and the tip.
            diff = {frm: {'balance': {'*': {'from': hex(10**6), 'to': hex(10**6-1-tip-burn)}}},
                    to: {'balance': {'*': {'from': '0x5', 'to': hex(5+received+tip)}}}}
        else:  # The fee recipient sends the value, pays the fees and takes its own tip back.
            diff = {frm: {'balance': {'*': {'from': hex(10**6), 'to': hex(10**6-1-burn)}}}, to: {'balance': {'+': hex(received)}}}
        result = {'trace': [{'type': 'call', 'traceAddress': [], 'result': {'gasUsed': '0x0', 'output': '0x'}}], 'stateDiff': diff}
        return [c['status'] for c in assess(case, {'status': 'result', 'response': {'result': result}}, {}, {'H16'})]

    def test_a_fee_recipient_that_sends_or_receives_the_value_settles(self):
        for price in [0, 2]:  # The zero-fee rule, and a tip of 1 over the base fee of 1.
            for frm, to in [(self.sender, self.miner), (self.miner, '0x'+'33'*20)]:
                with self.subTest(price=price, sender=frm):
                    self.assertEqual(self.transfer(price, frm, to, 1), ['matches'])
                    self.assertEqual(self.transfer(price, frm, to, 2), ['change_needed'])

    def test_create_returning_runtime_pays_an_unmodelled_code_deposit(self):
        child = '0x60016000f3'
        available = 99979-32002
        forwarded = available-available//64
        sub, _, _ = execute(child, forwarded)
        returned = sub['ops'][-1]['ex']['used']-200  # one runtime byte costs 200 deposit gas
        def ex(used, push, mem=None): return {'used': used, 'push': push, 'mem': mem, 'store': None}
        ops = [{'pc': pc, 'cost': cost, 'ex': ex(used, push, mem), 'sub': None} for pc, cost, used, push, mem in [
            (0, 3, 99997, ['0x60016000f3'], None), (6, 3, 99994, ['0x0'], None),
            (8, 6, 99988, [], {'off': 0, 'data': '0x'+'00'*27+'60016000f3'}),
            (9, 3, 99985, ['0x5'], None), (11, 3, 99982, ['0x1b'], None), (13, 3, 99979, ['0x0'], None)]]
        ops.append({'pc': 15, 'cost': 32002+forwarded, 'ex': ex(available-forwarded+returned, ['0x'+'11'*20]), 'sub': sub})
        ops.append({'pc': 16, 'cost': 0, 'ex': ex(ops[-1]['ex']['used'], []), 'sub': None})
        self.assertEqual(local_invariants({'code': '0x6460016000f36000526005601b6000f000', 'ops': ops}), [])

    def test_failed_callmany_creation_leaves_its_address_absent(self):
        code = '0x60016000f3'
        address = created_address(self.sender, 0)
        case = {'name': 'failed-create-then-fund',
                'context': {'_alloc': {self.sender: {'balance': '0x1000000'}}, '_codes': {self.sender: '0x'}},
                'request': {'method': 'trace_callMany', 'params': [[
                    [{'from': self.sender, 'data': code, 'gas': hex(intrinsic(code, True)+1)}, ['stateDiff']],
                    [{'from': self.sender, 'to': address, 'gas': '0x5208', 'value': '0x1'}, ['stateDiff']]], 'latest']}}
        first = {self.sender: {'balance': '=', 'nonce': {'*': {'from': '0x0', 'to': '0x1'}}, 'code': '=', 'storage': {}}}
        second = {self.sender: {'balance': {'*': {'from': '0x1000000', 'to': '0xffffff'}}, 'nonce': {'*': {'from': '0x1', 'to': '0x2'}}, 'code': '=', 'storage': {}},
                  address: {'balance': {'+': '0x1'}, 'nonce': {'+': '0x0'}, 'code': {'+': '0x'}, 'storage': {}}}
        checks = assess(case, {'status': 'result', 'response': {'result': [{'stateDiff': first}, {'stateDiff': second}]}}, {}, {'H17'})
        self.assertEqual({c['status'] for c in checks}, {'matches'}, checks)

    def test_refund_bound_does_not_prove_exact_accounting(self):
        target = '0x'+'33'*20
        case = {'name': 'zero-to-one-no-refund',
                'context': {'_head': {'number': '0x1'}, '_blocks': {'0x1': {'number': 1, 'base_fee': 1, 'miner': self.miner, 'transactions': []}},
                            '_alloc': {self.sender: {'balance': '0x1000000'}, target: {'code': '0x600160005500'}},
                            '_codes': {self.sender: '0x', target: '0x600160005500'}},
                'request': {'method': 'trace_call', 'params': [{'from': self.sender, 'to': target, 'gas': '0x186a0', 'gasPrice': '0x2'}, ['trace', 'stateDiff'], 'latest']}}
        charged = 40000  # the real charge is 43,106: a zero-to-one SSTORE has no refund
        result = {'trace': [{'type': 'call', 'traceAddress': [], 'result': {'gasUsed': hex(22106), 'output': '0x'}}],
                  'stateDiff': {self.sender: {'balance': {'*': {'from': hex(1000000), 'to': hex(1000000-2*charged)}}}, self.miner: {'balance': {'+': hex(charged)}}}}
        checks = [c for c in assess(case, {'status': 'result', 'response': {'result': result}}, {}, {'H16'}) if c['topic'] == 'H15']
        self.assertTrue(checks)
        self.assertNotIn('matches', {c['status'] for c in checks}, checks)

    def test_untouched_account_storage_gives_the_exact_refund(self):
        target = '0x'+'33'*20
        case = {'name': 'zero-to-one-no-refund',
                'context': {'_head': {'number': '0x1'}, '_blocks': {'0x1': {'number': 1, 'base_fee': 1, 'miner': self.miner, 'transactions': []}},
                            '_alloc': {self.sender: {'balance': '0x1000000'}, target: {'code': '0x600160005500'}},
                            '_codes': {self.sender: '0x', target: '0x600160005500'}},
                'request': {'method': 'trace_call', 'params': [{'from': self.sender, 'to': target, 'gas': '0x186a0', 'gasPrice': '0x2'}, ['trace', 'stateDiff'], 'latest']}}
        # No fixture transaction or code reaches the target, so its slot starts at genesis zero and a
        # zero-to-one SSTORE has no refund: the call is charged its full 43,106 gas.
        charged = 43106
        result = {'trace': [{'type': 'call', 'traceAddress': [], 'result': {'gasUsed': hex(22106), 'output': '0x'}}],
                  'stateDiff': {self.sender: {'balance': {'*': {'from': hex(1000000), 'to': hex(1000000-2*charged)}}}, self.miner: {'balance': {'+': hex(charged)}}}}
        checks = [c for c in assess(case, {'status': 'result', 'response': {'result': result}}, {}, {'H16'}) if c['topic'] == 'H15']
        self.assertEqual([c['status'] for c in checks], ['matches'], checks)
        self.assertIn('less the modelled refund 0', checks[0]['detail'])

    def test_capture_cleanup_only_removes_its_own_artifacts(self):
        from unittest.mock import patch
        from trace_interop import cli
        listings = {('volume', 'ls'): 'old-volume\nnew-volume\n', ('images', '-q'): ''}
        def fake(*args, capture=False):
            return listings.get(args[1:3], '') if args[1] != 'images' or '--filter' not in args or 'dangling=true' not in args else ''
        with patch.object(cli, 'run', side_effect=fake), patch.object(cli.subprocess, 'run') as command:
            cli.remove_capture_leftovers(({'old-volume'}, set()), ['trace-interop/reth:abc'])
        removed = [call.args[0] for call in command.call_args_list]
        self.assertIn(['docker', 'volume', 'rm', 'new-volume'], removed)
        self.assertIn(['docker', 'image', 'rm', 'trace-interop/reth:abc'], removed)
        self.assertFalse(any('old-volume' in c for c in removed))
        self.assertFalse(hasattr(cli, 'untag_superseded_builds'))


class ScenarioSetupTests(unittest.TestCase):
    def test_failed_engine_step_is_reported_as_the_setup_cause(self):
        from trace_interop.scenarios import verify_setup
        launches = [{'name': 'client launch (erigon_development)', 'pass': False,
                     'log': 'interop Engine engine_newPayloadV4: reply=VALID\nInvalid forkchoice state\n'},
                    {'name': 'client launch (besu_release)', 'pass': True, 'log': ''}]
        ok, detail = verify_setup({'selected_cases': [], 'head': {}}, {}, {}, 'erigon_development', launches)
        self.assertEqual((ok, detail), (False, 'Scenario setup stopped: Invalid forkchoice state'))
