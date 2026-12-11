"""Transaction identity, state-existence and accounting models for frozen cases."""
import re

import rlp
from eth_hash.auto import keccak

from .chain_model import decode_transaction, resolve_block
from .oracles import TREE
from .rules import accounting_topic
from .vm_model import intrinsic, execute, differences, reported_environment, sstore_refund, UnsupportedProgram, OutOfGas
from functools import lru_cache


# Mainnet precompiles count up from 0x01 and EIP-7587 reserves 0x100-0x1ff for rollup ones;
# the models do not execute them.
PRECOMPILES = range(0x01, 0x200)


def mapping(value):
    return value if isinstance(value, dict) else {}


def quantity(value):
    try:
        return int(value,16) if isinstance(value,str) else None
    except ValueError:
        return None


def hexed(value, digits='*'):
    """Whether `value` is 0x-prefixed hex with `digits`, a regex count, digits."""
    return isinstance(value,str) and re.fullmatch('0x[0-9a-fA-F]'+digits,value) is not None


def marker(change):
    """The marker of a well-formed field or slot change, None for a malformed or missing one."""
    if change=='=':
        return '='
    if not isinstance(change,dict) or len(change)!=1:
        return None
    (kind,value),=change.items()
    if kind=='*':
        value=mapping(value)
        values=[value['from'],value['to']] if set(value)=={'from','to'} else [None]
    else:
        values=[value]
    return kind if kind in ['+','-','*'] and all(map(hexed,values)) else None


def account_markers(account):
    """The markers on an account diff's balance, nonce and code, and on its storage slots; an
    omitted storage member lists no slots (the schema requires it)."""
    account=mapping(account)
    storage=account.get('storage',{})
    return ({marker(account.get(k)) for k in ['balance','nonce','code']},
            {marker(s) for s in storage.values()} if isinstance(storage,dict) else {None})


def created_address(sender, nonce):
    return '0x'+keccak(rlp.encode([bytes.fromhex(sender[2:]),nonce]))[-20:].hex()


def creation_outcome(initcode, gas, exists, address):
    """Runtime code a top-level creation with this execution gas installs, False if it provably
    creates nothing, or None when the model cannot establish the outcome."""
    if address in exists:
        return None  # A collision depends on the address's nonce and code.
    return deployment_outcome(initcode, gas)


@lru_cache(maxsize=256)
def deployment_outcome(initcode, gas):
    """A constructor's proven finalized runtime, False on proven failure, otherwise None."""
    try:
        steps,output,reverted=execute(initcode,gas,environment={'FRESH_ACCOUNT':True})
    except OutOfGas:
        return False
    except UnsupportedProgram:
        return None
    runtime=bytes.fromhex(output[2:])
    remaining=steps['ops'][-1]['ex']['used'] if steps['ops'] else gas
    if reverted or len(runtime)>24576 or runtime[:1]==b'\xef' or remaining<200*len(runtime):
        return False
    return output


def internal_creations(tx, codes, nonces):
    """Addresses of the internal creations a transaction makes, advancing each creator's nonce.

    The retained chains' only internal creation is the calltree's: one CREATE of
    oracles.CHILD_INIT per execution, whose constructor self-destructs (oracles.anchor
    anchors both frames). A child absent before the transaction is absent after it.
    """
    if str(tx['to']).lower() != TREE or codes.get(TREE, '0x') == '0x':
        return []
    nonce = nonces.get(TREE, 0)
    nonces[TREE] = nonce+1
    return [created_address(TREE, nonce)]


def born_accounts(tx, exists, nonces):
    """Accounts absent before the transaction that its top level provably leaves existing:
    a value recipient and a creation the model proves to deploy."""
    if tx['to'] is not None:
        return [tx['to'].lower()] if tx['value'] and tx['to'].lower() not in exists else []
    address = created_address(tx['sender'], nonces.get(tx['sender'], 0))
    # Omitted or null gas uses a provisional model budget; defaulting is checked separately.
    # An explicit 0 is a zero limit (H15), not an omission.
    gas = 10_000_000 if tx['gas'] is None else tx['gas']-intrinsic(tx['data'], True)-tx.get('intrinsic_extra', 0)
    return [address] if isinstance(creation_outcome(tx['data'], gas, exists, address), str) else []


def call_transaction(call):
    """The transaction an unsigned call object describes, None for one the model cannot represent.
    An explicit null member is omitted (H14)."""
    if not isinstance(call,dict):
        return None
    c={k:v for k,v in call.items() if v is not None}
    tx={'sender':c.get('from','0x'+'00'*20),'to':c.get('to'),'value':quantity(c.get('value','0x0')),
        'data':c.get('data',c.get('input','0x')),'gas':quantity(c['gas']) if 'gas' in c else None,
        'price_cap':quantity(c.get('gasPrice',c.get('maxFeePerGas','0x0'))),
        'tip_cap':quantity(c.get('gasPrice',c.get('maxPriorityFeePerGas','0x0'))),
        'authorizations':[],'nonce':quantity(c.get('nonce','0x0'))}
    addresses=[tx['sender']]+([tx['to']] if 'to' in c else [])
    if (not all(hexed(a,'{40}') for a in addresses) or not hexed(tx['data']) or len(tx['data'])%2
            or None in [tx[k] for k in ['value','price_cap','tip_cap','nonce']] or 'gas' in c and tx['gas'] is None):
        return None
    return dict(tx,sender=tx['sender'].lower(),to=tx['to'] and tx['to'].lower())


def transactions(case):
    context = case['context']
    blocks = context.get('_blocks', {})
    request = case['request']
    method, params = request['method'], request.get('params', [])
    head = context.get('_head', {}).get('number')
    position=1 if method=='trace_callMany' else 2
    selected = params[position] if method in ['trace_call','trace_callMany'] and len(params)>position else head
    block = resolve_block(context, selected)
    if method == 'trace_replayBlockTransactions':
        block = resolve_block(context, params[0])
        return [(tx,block,i) for i,tx in enumerate(mapping(block).get('transactions',[]))]
    if method in ['trace_replayTransaction','trace_transaction']:
        return [(tx,b,i) for b in blocks.values() for i,tx in enumerate(b['transactions']) if tx['hash']==params[0]]
    if method == 'trace_rawTransaction':
        if len(params)>2:
            return []  # Explicit block extension has its own unresolved contract.
        try:
            return [(decode_transaction(bytes.fromhex(params[0][2:])),block,None)]
        except (ValueError,IndexError,rlp.exceptions.RLPException):
            return []
    if method in ['trace_call','trace_callMany']:
        bundle = params[0] if params and isinstance(params[0],list) else [None]
        calls = params[:1] if method=='trace_call' else [c[0] if isinstance(c,list) and len(c)>1 else None for c in bundle]
        # Each item follows the earlier ones, so one unmodellable item leaves the bundle unmodelled.
        models = [call_transaction(c) for c in calls]
        return [(tx,block,None) for tx in models] if None not in models else []
    return []


def delegation(address):
    return '0x' if int(address,16)==0 else '0xef0100'+address[2:]


def authorize(tx, exists, codes, nonces, chain_id):
    """Apply valid EIP-7702 tuples in order, after the sender nonce increment; return the applied tuples.
    A tuple without a recovered authority has an invalid signature and is skipped."""
    applied=[]
    for auth in tx['authorizations']:
        authority=auth['authority']
        code=codes.get(authority,'0x')
        if (authority is None or auth['chain_id'] not in [0,chain_id] or auth['nonce']!=nonces.get(authority,0)
                or code not in ['0x',None] and not code.startswith('0xef0100')):
            continue
        exists.add(authority)
        codes[authority]=delegation(auth['address'])
        nonces[authority]=auth['nonce']+1
        applied.append(auth)
    return applied


def prestate(context, block, index):
    """Known endpoint existence/code/nonce from genesis and preceding signed fixtures.

The retained chains only create persistent contracts at top level. The calltree's
internal constructor self-destructs within the same transaction.
"""
    codes = dict(context.get('_codes', {}))
    exists = set(context.get('_alloc', {}))
    nonces = {a:int(v.get('nonce','0x0'),16) for a,v in context.get('_alloc', {}).items()}
    for b in context.get('_blocks', {}).values():
        if b['number'] > block.get('number',-1):
            continue
        for i,tx in enumerate(b['transactions']):
            if b['number']==block.get('number') and index is not None and i>=index:
                break
            exists.add(tx['sender'])
            codes.setdefault(tx['sender'],'0x')
            nonces[tx['sender']]=tx['nonce']+1
            if tx['to'] is None:
                address=created_address(tx['sender'],tx['nonce'])
                gas=tx['gas']-intrinsic(tx['data'],True)-tx.get('intrinsic_extra',0)
                runtime=creation_outcome(tx['data'],gas,exists,address)
                if isinstance(runtime,str):
                    exists.add(address)
                    codes[address]=runtime
                    nonces[address]=1
                elif runtime is None:
                    # Code without proven existence denotes an uncertain creation, not a birth.
                    codes[address]=None
            elif tx['value']:
                exists.add(tx['to'])
                codes.setdefault(tx['to'],'0x')
            internal_creations(tx,codes,nonces)
            authorize(tx,exists,codes,nonces,context.get('_chain_id'))
        # Fees create the recipient if nonzero. Every nonempty fixture block has
        # positive tips; the dedicated model chain has empty blocks and no miner.
        if b['transactions'] and (b['number'] < block.get('number',-1) or index is None or index>0):
            exists.add(b['miner'])
            codes.setdefault(b['miner'],'0x')
    return exists,codes,nonces


def execution_code(tx,codes,exists,nonces,chain_id):
    codes,exists,nonces=dict(codes),set(exists),dict(nonces)
    nonces[tx['sender']]=nonces.get(tx['sender'],0)+1
    authorize(tx,exists,codes,nonces,chain_id)
    code=tx['data'] if tx['to'] is None else codes.get(tx['to'],'0x' if tx['to'] not in exists else None)
    if isinstance(code,str) and code.startswith('0xef0100'):
        target='0x'+code[8:]
        code=codes.get(target,'0x' if target not in exists else None)
    return code


def root_environment(tx, block, context, method):
    """Independent block, transaction and anchored-storage inputs for executing a root frame."""
    env={'GASPRICE':min(tx['price_cap'],block.get('base_fee',0)+tx['tip_cap']),
         'BASEFEE':block.get('base_fee',0),'NUMBER':block.get('number',0),
         'TIMESTAMP':block.get('timestamp',0),'GASLIMIT':block.get('gas_limit',0),
         'CALLVALUE':tx['value'] or 0,'ORIGIN':int(tx['sender'],16),
         'COINBASE':int(block.get('miner','0x0'),16),'CHAINID':context.get('_chain_id',0),
         'PREVRANDAO':block.get('prev_randao',0)}
    # H15: an unsigned call with a zero effective price runs with BASEFEE 0.
    if method in ['trace_call','trace_callMany'] and env['GASPRICE']==0:env['BASEFEE']=0
    # The frozen revert contract only reads this slot; no fixture
    # transaction can change it. Its expected zero is independent.
    if tx['to']=='0x9dcd17433742f4c0ca53122ab541d0ba67fc27d3':env['STORAGE']={0x42ff:0}
    # A corpus may anchor the root account's slots at a mined transaction's start.
    anchors=context.get('storage_anchors',{}).get(tx.get('hash'))
    if anchors:env['STORAGE']={int(k,16):int(v,16) for k,v in anchors.items()}
    return env


def opcodes(code):
    raw=bytes.fromhex(code[2:])
    i=0
    while i<len(raw):
        yield raw[i]
        i+=1+(raw[i]-0x5f if 0x60<=raw[i]<=0x7f else 0)


def modelled_execution(tx, block, context, method, code, storage=None):
    """The execution gas and the refund counter of an independently executable root program, or
    None. `storage`, when known, is the root account's complete storage at the transaction's start."""
    if not isinstance(code,str) or code in ['0x',''] or tx['gas'] is None:
        return None  # Omitted gas takes the client's default (H15): no independent budget.
    env=root_environment(tx,block,context,method)
    if storage is not None:
        env.update(STORAGE=storage,COMPLETE_STORAGE=True)
    try:
        gas=tx['gas']-intrinsic(tx['data'],tx['to'] is None)-tx.get('intrinsic_extra',0)
        steps,_,_=execute(code,gas,'0x' if tx['to'] is None else tx['data'],env)
    except (UnsupportedProgram,ValueError,KeyError):
        return None
    return gas-steps['ops'][-1]['ex']['used'],steps['refund']


def modelled_refund(tx, block, context, method, code, storage=None):
    """The refund counter of an independently executable root program, or None."""
    modelled=modelled_execution(tx,block,context,method,code,storage)
    return None if modelled is None else modelled[1]


def genesis_storage(context, address):
    """An account's complete storage at any fixture block, its genesis slots, when no fixture
    transaction targets or names it and no other genesis code names it; None otherwise."""
    if not address:
        return None
    name=address.lower().removeprefix('0x')
    if any(name in str(code).lower() for a,code in context.get('_codes',{}).items() if a!=address.lower()):
        return None
    for b in context.get('_blocks',{}).values():
        for tx in b['transactions']:
            if tx['to']==address.lower() or name in tx['data'].lower():
                return None
    return {int(k,16):int(v,16) for k,v in mapping(mapping(context.get('_alloc',{}).get(address.lower())).get('storage')).items()}


def bundle_storage(context, block, method, priors, tx, codes, exists, nonces):
    """The root account's complete storage when `tx` starts, after the bundle items before it, or
    None. Each item is its own transaction, so an earlier item's surviving writes are the next
    item's original values."""
    storage=genesis_storage(context,tx['to'])
    for prior in priors if storage is not None else []:
        if prior['to']!=tx['to']:
            # Another account's code can only reach this one by naming it, which genesis_storage
            # rules out for genesis code; a bundle creation's initcode is the item's own data.
            if prior['to'] is None and tx['to'].removeprefix('0x') in prior['data'].lower():
                return None
            continue
        code=execution_code(prior,codes,exists,nonces,context.get('_chain_id'))
        env=dict(root_environment(prior,block,context,method),STORAGE=storage,COMPLETE_STORAGE=True)
        try:
            gas=10_000_000 if prior['gas'] is None else prior['gas']-intrinsic(prior['data'],False)
            steps,_,_=execute(code,gas,prior['data'],env)
        except (UnsupportedProgram,ValueError,KeyError,TypeError):
            return None
        storage={**storage,**steps['writes']}
    return storage


def traced_refund(vm, frames, diff, codes):
    """The EIP-3529 refund counter, before the one-fifth cap, of a multi-frame execution: its
    vmTrace SSTOREs in execution order, placed in each frame's storage context by the call frames
    and priced from the state diff's original values. None when a frame cannot be placed or a
    write lacks its reported store. Failed frames keep no writes and no refund."""
    if not isinstance(frames,list) or not isinstance(diff,dict):
        return None
    children,paths={},set()
    for f in frames:
        path=mapping(f).get('traceAddress')
        if not isinstance(path,list) or any(type(i) is not int or i<0 for i in path) or tuple(path) in paths:
            return None
        if path:
            siblings=children.setdefault(tuple(path[:-1]),[])
            if tuple(path[:-1]) not in paths or path[-1]!=len(siblings):
                return None
            siblings.append(f)
        paths.add(tuple(path))
    roots=[f for f in frames if f['traceAddress']==[]]
    if len(roots)!=1 or not isinstance(vm,dict):
        return None
    if roots[0].get('error'):
        return 0
    codes=dict(codes)

    def callee(frame):
        action=mapping(frame.get('action'))
        if frame.get('type')=='create':
            return action.get('init'), mapping(frame.get('result')).get('address')
        return codes.get(str(action.get('to')).lower(),'0x'), str(action.get('to')).lower()

    writes=[]

    def walk(node, context, path):
        if not hexed(node.get('code')) or not isinstance(node.get('ops'),list):
            raise ValueError('missing VM code or operations')
        code=bytes.fromhex(node['code'][2:])
        if code and not node['ops']:
            raise ValueError('missing execution of nonempty code')
        queue=list(children.get(tuple(path),[]))
        for op in node['ops']:
            pc=mapping(op).get('pc')
            if type(pc) is not int or pc<0:
                raise ValueError('invalid VM program counter')
            ex=op.get('ex')
            if pc<len(code) and code[pc]==0x55:
                store=mapping(ex).get('store')
                if not all(hexed(mapping(store).get(k),'{1,64}') for k in ('key','val')):
                    raise ValueError('an executed SSTORE lacks its store')
                writes.append((context,int(store['key'],16),int(store['val'],16)))
            sub=op.get('sub')
            if sub is None:
                continue
            if not isinstance(sub,dict):
                raise ValueError('malformed child VM trace')
            if str(sub.get('code','0x')) in ['0x',''] and not sub.get('ops'):
                if queue and callee(queue[0])[0] in ['0x','',None]:
                    queue.pop(0)  # A call into an account without code may or may not have a frame.
                continue
            while queue and callee(queue[0])[0] in ['0x','',None]:
                queue.pop(0)
            if not queue or str(callee(queue[0])[0]).lower()!=str(sub.get('code')).lower():
                raise ValueError('a vmTrace frame does not match the next call frame')
            frame=queue.pop(0)
            kind=mapping(frame.get('action')).get('callType')
            target=context if kind in ['delegatecall','callcode'] else callee(frame)[1]
            if frame.get('type')=='create' and target:
                codes[target.lower()]=mapping(frame.get('result')).get('code','0x')
            if not frame.get('error'):
                walk(sub,str(target).lower(),frame['traceAddress'])
        if any(callee(f)[0] not in ['0x','',None] for f in queue):
            raise ValueError('a call into code has no VM execution')

    # A slot the state diff reports starts at its `from`; any other written slot ends where it started.
    original,final={},{}
    try:
        root_code,root=callee(roots[0])
        if root_code not in ['0x','',None] and str(vm.get('code')).lower()!=str(root_code).lower():
            return None
        walk(vm,root,[])
        for address,account in diff.items():
            if not isinstance(address,str) or not isinstance(account,dict) or not isinstance(account.get('storage',{}),dict):
                return None
            for key,change in account.get('storage',{}).items():
                kind=marker(change)
                if kind is None or not hexed(key,'{1,64}'):
                    raise ValueError('a malformed slot change has no known start')
                if kind!='=':
                    start='0x0' if kind=='+' else change['*']['from'] if kind=='*' else change['-']
                    end='0x0' if kind=='-' else change['*']['to'] if kind=='*' else change['+']
                    slot=(address.lower(),int(key,16))
                    if slot in original or not all(hexed(v,'{1,64}') for v in (start,end)):
                        return None
                    original[slot],final[slot]=int(start,16),int(end,16)
    except (ValueError,KeyError,TypeError):
        return None
    last={(context,key):value for context,key,value in writes}
    if any(last.get(slot)!=value for slot,value in final.items()):
        return None
    original={**last,**original}
    current,refund={},0
    for context,key,value in writes:
        slot=(context,key)
        refund+=sstore_refund(original[slot],current.get(slot,original[slot]),value)
        current[slot]=value
    return refund


def settled_gas(deltas, miner, low, high, miner_price, burn_price, blob, moved=0):
    """Return the charged gas in [low, high] that settles every observed balance exactly, if any.

    The fee recipient's balance changes by miner_price per gas, its tip, plus moved, the wei it
    otherwise gains or loses. blob is wei removed from supply besides the base fee: the blob fee and
    any balance destroyed."""
    if any(v is None for v in deltas) or miner is None:
        return None
    total=sum(deltas)
    gas=(miner-moved)//miner_price if miner_price else -(total+blob)//burn_price if burn_price else low
    return gas if low<=gas<=high and miner==miner_price*gas+moved and total==-(burn_price*gas+blob) else None


def balance_delta(change):
    if change == '=':
        return 0
    if not isinstance(change,dict) or len(change)!=1:
        return None
    if '+' in change:
        return quantity(change['+'])
    if '-' in change:
        n=quantity(change['-'])
        return -n if n is not None else None
    pair=change.get('*')
    if isinstance(pair,dict):
        before,after=quantity(pair.get('from')),quantity(pair.get('to'))
        return after-before if before is not None and after is not None else None
    return None


def assess(case, observation, peers, topics):
    if not topics:
        return []
    context=case['context']
    method=case['request']['method']
    result=mapping(observation.get('response')).get('result')
    if observation.get('status')!='result':
        return []
    models=transactions(case)
    envelopes=result if method in ['trace_replayBlockTransactions','trace_callMany'] and isinstance(result,list) else [result]
    checks=[]
    def observed(name):
        value=mapping(peers.get(name))
        return mapping(value.get('response')).get('result') if value.get('status')=='result' else None
    def add(topic,ok,requirement,detail=''):
        checks.append(dict(topic=topic,status='matches' if ok else 'change_needed',requirement=requirement,detail=detail))
    for i,(tx,block,index) in enumerate(models):
        e=mapping(envelopes[i]) if i<len(envelopes) else {}
        diff=e.get('stateDiff')
        # Clients may checksum addresses; the models' addresses are lowercase.
        accounts={a.lower():v for a,v in diff.items()} if isinstance(diff,dict) else {}
        params=case['request']['params']
        modes=params[0][i][1] if method=='trace_callMany' else params[1] if len(params)>1 else []
        state_requested=isinstance(modes,list) and 'stateDiff' in modes
        if block is None and context.get('_blocks'):
            needed = topics & {'H18','H19','H20'} | (topics & {'H16','H17','H26'} if state_requested else set())
            for topic in sorted(needed):
                checks.append(dict(topic=accounting_topic(method) if topic=='H16' else topic,
                    status='blocked',requirement='Resolve the selected block independently before modelling execution.',
                    detail='The selector has no independently established frozen header.'))
            continue
        block = mapping(block)  # Small synthetic models may supply genesis state without a chain.
        for topic in sorted(topics & {'H16','H17'}) if state_requested else []:
            if not isinstance(diff,dict):
                if topic == 'H17':
                    checks.append(dict(topic=topic,status='blocked',
                        requirement='Inspect account-existence markers in the requested state diff.',
                        detail='No state-diff object was returned; account markers cannot be assessed.'))
                else:
                    add(topic,False,'The declared state-diff fixture returns the requested account changes.')
        exists,codes,nonces=prestate(context,block,index)
        # Earlier bundle items persist: the sender's nonce, a modelled creation and
        # a funded recipient. Internal value recipients are not modelled, and an
        # unmodelled creation leaves its address undetermined.
        unknown=set(codes)-exists
        for prior,_,_ in models[:i] if method=='trace_callMany' else []:
            exists.add(prior['sender'])
            codes.setdefault(prior['sender'],'0x')
            nonce=nonces.get(prior['sender'],0)
            nonces[prior['sender']]=nonce+1
            if prior['to'] is None:
                # Only a creation the model proves to survive, with the item's own gas, exists.
                address=created_address(prior['sender'],nonce)
                # Omitted or null gas uses a provisional model budget; an explicit 0 is a zero limit.
                gas=10_000_000 if prior['gas'] is None else prior['gas']-intrinsic(prior['data'],True)
                runtime=creation_outcome(prior['data'],gas,exists,address)
                if runtime is None:
                    unknown.add(address)
                elif runtime:
                    exists.add(address);codes[address]=runtime;nonces[address]=1
            elif prior['value']:
                exists.add(prior['to'])
                codes.setdefault(prior['to'],'0x')
            internal_creations(prior,codes,nonces)
            if prior['price_cap']>block.get('base_fee',0) and block.get('miner'):
                exists.add(block['miner'])
        # Endpoint existence: an account absent before the transaction is either created and
        # destroyed within it, so absent after it and omitted (H26), or born with + markers (H17).
        temporary=[a for a in internal_creations(tx,codes,dict(nonces)) if a not in exists]
        if 'H26' in topics and temporary and state_requested and isinstance(diff,dict):
            reported=[f'{a}: {accounts[a]}' for a in temporary if a in accounts]
            add('H26',not reported,'An account created and destroyed within the transaction is absent at both endpoints and has no account diff.',
                '; '.join(reported) or 'Temporary account '+', '.join(temporary)+'.')
        if 'H18' in topics and tx['authorizations']:
            after_exists,after_codes,after_nonces=set(exists),dict(codes),dict(nonces)
            after_nonces[tx['sender']]=nonces.get(tx['sender'],0)+1
            applied=authorize(tx,after_exists,after_codes,after_nonces,context.get('_chain_id'))
            for authority in dict.fromkeys(a['authority'] for a in tx['authorizations'] if a['authority']):
                born=authority not in exists and authority in after_exists
                def change(before,after):
                    return {'+':after} if born else '=' if before==after else {'*':{'from':before,'to':after}}
                want={'code':change(codes.get(authority,'0x'),after_codes.get(authority,'0x')),
                      'nonce':change(hex(nonces.get(authority,0)),hex(after_nonces.get(authority,0)))}
                account=mapping(accounts.get(authority))
                count=sum(a['authority']==authority for a in applied)
                add('H18',isinstance(diff,dict) and all(account.get(k,'=')==v for k,v in want.items()),
                    'Valid authorization tuples, folded per authority in order, change the recovered authority from its independently reconstructed code and nonce; invalid tuples change nothing.',
                    f'Authority {authority}; {count} of {sum(a["authority"]==authority for a in tx["authorizations"])} tuples valid; expected {want}.')
        if 'H17' in topics and state_requested and isinstance(diff,dict):
            bad=[]
            for address,account in diff.items():
                address=address.lower()
                if address in unknown or address in temporary:
                    continue  # H26 judges a reported temporary account.
                fields,slots=account_markers(account)
                if address not in exists:
                    if fields!={'+'}:
                        bad.append(address+': new account lacks creation markers for all fields')
                    elif slots-{'+'} or not all(quantity(s['+']) for s in account.get('storage',{}).values()):
                        bad.append(address+': new account storage is not its created nonzero slots')
                elif fields=={'-'}:
                    # A deletion's slots are H26's. A codeless account with a nonce can neither
                    # self-destruct nor be an empty touched account, so it survives.
                    if codes.get(address)=='0x' and (nonces.get(address,0) or address==tx['sender']):
                        bad.append(address+': surviving account has deletion markers')
                elif '+' in fields|slots:
                    bad.append(address+': existing account has creation markers')
                elif '-' in fields|slots:
                    bad.append(address+': surviving account has deletion markers')
                elif fields-{'=','*'} or slots-{'*'}:
                    bad.append(address+': existing account lacks = or * markers')
            births = set(born_accounts(tx,exists,nonces))
            bad+=[address+': new account omitted' for address in births-unknown if address not in accounts]
            uncertain = unknown & (set(accounts) | births)
            if uncertain and not bad:
                checks.append(dict(topic='H17',status='blocked',
                    requirement='Establish account existence before judging birth markers.',
                    detail='Prior creation outcome is unknown for '+', '.join(sorted(uncertain))+'.'))
            else:
                add('H17',bool(diff) and not bad,'State-diff account markers agree with genesis and prior signed-transaction existence, including empty fields; a modelled new account is reported.', '; '.join(bad[:4]))
        if topics & {'H19','H20'}:
            code=execution_code(tx,codes,exists,nonces,context.get('_chain_id'))
            if code is not None:
                vm=e.get('vmTrace')
                if 'H19' in topics:
                    add('H19',isinstance(vm,dict) and vm.get('code')==code,
                        'The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs.',
                        f'Expected source {code[:100]}.')
                # Omitted gas takes the client's default (H15): post-step gas has no independent start.
                if 'H20' in topics and not case.get('state_gas') and code not in ['0x',''] and tx['gas'] is not None:
                    env=root_environment(tx,block,context,method)
                    try:
                        gas=tx['gas']-intrinsic(tx['data'],tx['to'] is None)-tx.get('intrinsic_extra',0)
                        if mapping(case.get('model')).get('environment'):
                            # H15 judges this program's environment words; see coverage.supplement.
                            env=reported_environment(vm,env)
                        want,output,reverted=execute(code,gas,'0x' if tx['to'] is None else tx['data'],env)
                    except (UnsupportedProgram,ValueError,KeyError):
                        pass  # The separately reported local relation still applies.
                    else:
                        errors=differences(vm,want)
                        add('H20',not errors,'The independently executable replay/raw root has exact costs, post-step gas, stack and memory effects.', '; '.join(errors[:4]))
        if 'H16' not in topics or not state_requested or not isinstance(diff,dict):
            continue
        # The case declares an accounting fixture under H16; an unsigned call's accounting is H15's rule.
        accounting=accounting_topic(method)
        trace=e.get('trace')
        if not isinstance(trace,list) or not trace:
            # Same execution under another trace selection is a relational input,
            # not an independent gas oracle. Mined accounting uses receipt gas below.
            for c in context.get('cases',[]):
                req=c['request']
                original=case['request']
                if req['method']==method and req['params'][0]==original['params'][0] and req['params'][2:]==original['params'][2:]:
                    candidate=observed(c['name'])
                    if isinstance(candidate,dict) and candidate.get('trace'):
                        trace=candidate['trace'];break
        roots=[f for f in trace or [] if isinstance(f,dict) and f.get('traceAddress')==[]]
        def receipt_gas(receipt):
            receipt=mapping(receipt)
            gas=quantity(receipt.get('gasUsed'))
            if (receipt.get('transactionHash')!=tx.get('hash') or receipt.get('blockHash')!=block.get('hash')
                    or gas is None or not 0<=gas<=tx['gas']):
                return None
            return gas
        receipt=observed('_control/receipt/'+tx.get('hash',''))
        gas=receipt_gas(receipt)
        if gas is None and tx.get('hash'):
            for c in context.get('cases',[]):
                if c['request']['method']=='eth_getTransactionReceipt' and c['request']['params']==[tx['hash']]:
                    receipt=observed(c['name'])
                    gas=receipt_gas(receipt)
        source='independent receipt'
        low=gas
        if gas is None and roots:
            used=quantity(mapping(roots[0].get('result')).get('gasUsed'))
            if used is not None:
                data=bytes.fromhex(tx['data'][2:])
                floor=21000+10*sum(1 if b==0 else 4 for b in data)
                spent=intrinsic(tx['data'],tx['to'] is None)+tx.get('intrinsic_extra',0)+used
                # Root gasUsed precedes the EIP-3529 refund of at most a fifth of the
                # spent gas. Only root code without SSTORE and without nested frames
                # is known not to refund.
                code=execution_code(tx,codes,exists,nonces,context.get('_chain_id'))
                refundable=code is None or len(trace)>1 or 0x55 in opcodes(code)
                refund,derived=None,'modelled'
                if refundable and len(trace)==1:
                    storage=bundle_storage(context,block,method,[p for p,_,_ in models[:i]] if method=='trace_callMany' else [],
                                           tx,codes,exists,nonces) if tx['to'] else None
                    refund=modelled_refund(tx,block,context,method,code,storage)
                elif refundable:
                    # The same call's vmTrace, from this or a sibling trace selection, places each SSTORE.
                    vm=e.get('vmTrace') or next((mapping(observed(c['name'])).get('vmTrace') for c in context.get('cases',[])
                            if c['request']['method']==method and c['request']['params'][0]==case['request']['params'][0]
                            and c['request']['params'][2:]==case['request']['params'][2:]
                            and isinstance(mapping(observed(c['name'])).get('vmTrace'),dict)), None) if method=='trace_call' else None
                    refund=traced_refund(vm,trace,diff,codes) if vm else None
                    derived='traced'
                if refund is not None:
                    # An exact EIP-3529 refund, capped at a fifth.
                    gas=low=max(spent-min(refund,spent//5),floor)
                    source=(f'root execution gas plus independently calculated Prague intrinsic/floor cost, less the {derived} refund {refund}'
                            + (' (from the vmTrace SSTOREs and the state diff)' if derived=='traced' else ''))
                else:
                    gas,low=max(spent,floor),max(spent-spent//5 if refundable else spent,floor)
                    source='root execution gas plus independently calculated Prague intrinsic/floor cost'+(', less any refund' if refundable else '')
        if gas is None and roots and len(trace)==1 and tx['to']:
            # A root reported without its gas, such as a failed frame with a null result, leaves the
            # independent execution of a program the bounded model covers.
            code=execution_code(tx,codes,exists,nonces,context.get('_chain_id'))
            storage=bundle_storage(context,block,method,[p for p,_,_ in models[:i]] if method=='trace_callMany' else [],
                                   tx,codes,exists,nonces)
            modelled=modelled_execution(tx,block,context,method,code,storage)
            if modelled is not None:
                data=bytes.fromhex(tx['data'][2:])
                spent=intrinsic(tx['data'],False)+tx.get('intrinsic_extra',0)+modelled[0]
                gas=low=max(spent-min(modelled[1],spent//5),21000+10*sum(1 if b==0 else 4 for b in data))
                source='independently modelled execution gas plus Prague intrinsic/floor cost'
        # A call that runs no code changes balances only by its value and fees.
        plain=(tx['to'] is not None and int(tx['to'],16) not in PRECOMPILES
               and execution_code(tx,codes,exists,nonces,context.get('_chain_id'))=='0x')
        if gas is None and plain and tx['data']=='0x' and not tx.get('intrinsic_extra'):
            gas,low,source=21000,21000,'independent simple-transfer model'
        if gas is None:
            checks.append(dict(topic=accounting,status='blocked',requirement='Check accounting against independent gas.',detail='No receipt gas or execution-gas witness was captured.'))
            continue
        blob=0
        if tx.get('type')==3:
            blob_gas,blob_price=quantity(mapping(receipt).get('blobGasUsed')),quantity(mapping(receipt).get('blobGasPrice'))
            if blob_gas is None or blob_price is None:
                checks.append(dict(topic=accounting,status='blocked',requirement='Check accounting against independent gas.',detail='The receipt lacks blob gas used or blob gas price.'))
                continue
            blob=blob_gas*blob_price
        # Wei destroyed by SELFDESTRUCT to self in the creating transaction (EIP-6780),
        # as independently derived by the corpus; it leaves no balance behind.
        removed=context.get('destroyed_wei',{}).get(tx.get('hash'),0)+blob
        base=block.get('base_fee',0)
        price=min(tx['price_cap'],base+tx['tip_cap'])
        # Fee-free calls explicitly bypass admission, but do not pay negative tips.
        tip_price,burn_price=max(price-base,0),min(price,base)
        deltas=[balance_delta(mapping(a).get('balance')) for a in diff.values()]
        miner=balance_delta(mapping(accounts.get(block.get('miner'))).get('balance','='))
        # The fee recipient may also receive the transaction's value, or send it and pay the fees as its sender.
        # The value moves unless the transaction failed, by its receipt or else its reported root frame.
        failed=quantity(mapping(receipt).get('status'))==0 if source=='independent receipt' else bool(roots and roots[0].get('error'))
        value=0 if failed else tx['value']
        paying=tx['sender']==block.get('miner')
        moved=value*((tx['to']==block.get('miner'))-paying)-(blob if paying else 0)
        settled=settled_gas(deltas,miner,low,gas,tip_price-(tip_price+burn_price)*paying,burn_price,removed,moved)
        if settled is not None and plain:
            # The sum settles; each account must too, or offsetting deltas would pass.
            want={}
            for address,amount in [(tx['sender'],-tx['value']-(tip_price+burn_price)*settled-blob),
                                   (tx['to'],tx['value']),(block.get('miner'),tip_price*settled)]:
                want[address]=want.get(address,0)+amount
            if any(balance_delta(mapping(accounts.get(a)).get('balance','='))!=want.get(a,0) for a in want.keys()|accounts.keys()):
                settled=None
        detail=f'Gas={gas if low==gas else f"{low}..{gas}"} ({source}), price={price}, expected tip={tip_price}/gas, burn={burn_price}/gas, blob fee and destroyed wei={removed}.'
        if low!=gas and settled is not None and (tip_price or burn_price):
            # Settling within the refund bound is consistent but does not prove the refund.
            # At zero fees, every possible refund gives the same exact balance obligations.
            checks.append(dict(topic=accounting,status='blocked',requirement='Check accounting against independent gas.',
                               detail='The refund is not independently derived; balances settle within the refund bound. '+detail))
            continue
        add(accounting,settled is not None,
            'Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys.',detail)
    return checks
