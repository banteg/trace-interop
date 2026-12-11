"""Bounded, independent straight-line Prague EVM model for trace discriminators.

No client response is an input. Unsupported programs fail closed. This is not a
general EVM: calls, creations and exceptional halts need separate fixtures. Storage is
modelled only for slots whose transaction-start values the fixture anchors in STORAGE, for
a fresh (just-created) account, whose slots start at zero, or for an account whose complete
storage STORAGE lists (COMPLETE_STORAGE), whose other slots are zero.
"""
import re


NAMES = {0: 'STOP', 1: 'ADD', 0x30: 'ADDRESS', 0x34: 'CALLVALUE',
         0x35: 'CALLDATALOAD', 0x36: 'CALLDATASIZE', 0x37: 'CALLDATACOPY',
         0x38: 'CODESIZE', 0x39: 'CODECOPY', 0x3a: 'GASPRICE',
         0x41: 'COINBASE', 0x42: 'TIMESTAMP', 0x43: 'NUMBER', 0x45: 'GASLIMIT',
         0x48: 'BASEFEE', 0x50: 'POP', 0x51: 'MLOAD', 0x52: 'MSTORE',
         0x53: 'MSTORE8', 0x58: 'PC', 0x59: 'MSIZE', 0x5a: 'GAS',
         0x5e: 'MCOPY', 0x5f: 'PUSH0', 0xf3: 'RETURN', 0xfd: 'REVERT'}
NAMES.update({i: 'PUSH'+str(i-0x5f) for i in range(0x60, 0x80)})
NAMES.update({i: 'DUP'+str(i-0x7f) for i in range(0x80, 0x90)})
NAMES.update({i: 'SWAP'+str(i-0x8f) for i in range(0x90, 0xa0)})
NAMES.update({0x14:'EQ',0x15:'ISZERO',0x1c:'SHR',0x33:'CALLER',0x32:'ORIGIN',
              0x44:'PREVRANDAO',0x46:'CHAINID',0x54:'SLOAD',0x55:'SSTORE',0x5c:'TLOAD',0x5d:'TSTORE',
              0x56:'JUMP',0x57:'JUMPI',0x5b:'JUMPDEST',0xa0:'LOG0',0xa1:'LOG1',
              0xf0:'CREATE',0xf1:'CALL',0xf2:'CALLCODE',0xf4:'DELEGATECALL',0xf5:'CREATE2',0xfa:'STATICCALL',0xff:'SELFDESTRUCT',3:'SUB'})


class UnsupportedProgram(ValueError):
    pass


class OutOfGas(UnsupportedProgram):
    """Execution provably halts for lack of gas, without a modeled VM trace."""


def sstore_refund(original, current, value):
    """The change one SSTORE makes to the EIP-3529 refund counter, under EIP-2200 semantics."""
    if current == value:
        return 0
    if original == current:
        return 4800 if original and not value else 0
    change = 0
    if original and not current:
        change -= 4800
    elif original and not value:
        change += 4800
    if original == value:
        change += 19900 if original == 0 else 2800
    return change


def intrinsic(data, creation=False):
    raw = bytes.fromhex(data.removeprefix('0x'))
    return 21000 + sum(4 if b == 0 else 16 for b in raw) + (32000 + 2*((len(raw)+31)//32) if creation else 0)


def execute(code, gas, calldata='0x', environment=None):
    raw = bytes.fromhex(code.removeprefix('0x'))
    data = bytes.fromhex(calldata.removeprefix('0x'))
    env = dict(environment or {})
    stack, memory, steps = [], bytearray(), []
    pc, output, reverted, refund = 0, '0x', False, 0
    jumpdests=set()
    cursor=0
    while cursor<len(raw):
        op=raw[cursor]
        if op==0x5b:jumpdests.add(cursor)
        cursor+=1+(op-0x5f if 0x60<=op<=0x7f else 0)

    # STORAGE anchors known slots; a fresh account (a creation's own address)
    # has only zero slots. Writes are tracked on top of the original values.
    written, transient = {}, {}

    def original_value(slot):
        storage=env.get('STORAGE',{})
        if slot in storage:
            return storage[slot]
        if env.get('FRESH_ACCOUNT') or env.get('COMPLETE_STORAGE'):
            return 0
        raise UnsupportedProgram('unanchored storage read')

    def slot_value(slot):
        return written[slot] if slot in written else original_value(slot)

    def expand(offset, size):
        if not size:
            return 0
        end = offset + size
        if end > 65536:
            raise UnsupportedProgram('model memory bound exceeded')
        old, new = len(memory)//32, max(len(memory)//32, (end+31)//32)
        memory.extend(bytes(32*new-len(memory)))
        return 3*(new-old) + new*new//512 - old*old//512

    try:
        while pc < len(raw):
            if len(steps) >= 1024:
                raise UnsupportedProgram('model step bound exceeded')
            at, op = pc, raw[pc]
            pc += 1
            cost, push, mem, store = 0, [], None, None
            if 0x60 <= op <= 0x7f:
                size = op-0x5f
                value = int.from_bytes(raw[pc:pc+size].ljust(size, b'\0'), 'big')
                pc += size
                cost, push = 3, [value]
                stack.append(value)
            elif op == 0x5f:
                cost, push = 2, [0]
                stack.append(0)
            elif 0x80 <= op <= 0x8f:
                value = stack[-(op-0x7f)]
                stack.append(value)
                cost, push = 3, stack[-(op-0x7f+1):]
            elif 0x90 <= op <= 0x9f:
                depth = op-0x8f
                stack[-1], stack[-1-depth] = stack[-1-depth], stack[-1]
                cost, push = 3, stack[-1-depth:]
            elif op == 1:
                value = (stack.pop()+stack.pop()) % (1 << 256)
                stack.append(value)
                cost, push = 3, [value]
            elif op in [0x14,0x15,0x1c,3]:
                a=stack.pop()
                value=int(a==0) if op==0x15 else int(a==stack.pop()) if op==0x14 else stack.pop()>>a if op==0x1c else (a-stack.pop())%(1<<256)
                stack.append(value)
                cost,push=3,[value]
            elif op in [0x56,0x57]:
                target=stack.pop()
                condition=stack.pop() if op==0x57 else 1
                cost=10 if op==0x57 else 8
                if condition:
                    if target not in jumpdests:
                        raise UnsupportedProgram('invalid jump destination')
                    pc=target
            elif op==0x5b:
                cost=1
            elif op in [0x54,0x55]:
                slot=stack.pop()
                warm=env.setdefault('_warm_slots',set())
                cold=0 if slot in warm else 2100
                # Gas checks that need no slot value halt before the slot is read.
                if op==0x54:
                    cost=cold or 100
                    if gas<cost:
                        raise OutOfGas('exceptional halt requires an OOG model')
                    now=slot_value(slot)
                    stack.append(now);push=[now]
                else:
                    value=stack.pop()
                    if gas<=2300:
                        raise OutOfGas('SSTORE sentry requires an OOG model')
                    now,before=slot_value(slot),original_value(slot)
                    # EIP-2200 with EIP-2929 cold surcharges and EIP-3529 refunds.
                    cost=cold+(20000 if before==0 else 2900) if now!=value and before==now else cold+100
                    refund+=sstore_refund(before,now,value)
                    written[slot]=value
                    store={'key':hex(slot),'val':hex(value)}
                warm.add(slot)
            elif op in [0x5c,0x5d]:
                slot=stack.pop()
                cost=100
                if op==0x5c:
                    value=transient.get(slot,0)
                    stack.append(value);push=[value]
                else:
                    transient[slot]=stack.pop()
            elif op == 0x50:
                stack.pop()
                cost = 2
            elif op in [0x51, 0x52, 0x53]:
                offset = stack.pop()
                size = 1 if op == 0x53 else 32
                cost = 3 + expand(offset, size)
                if op == 0x51:
                    value = int.from_bytes(memory[offset:offset+size], 'big')
                    stack.append(value)
                    push = [value]
                else:
                    value = stack.pop() % (1 << (size*8))
                    memory[offset:offset+size] = value.to_bytes(size, 'big')
                # Post-operation contents of the operand range, for reads too.
                mem = {'off': offset, 'data': '0x'+memory[offset:offset+size].hex()}
            elif op in [0x37, 0x39, 0x5e]:
                dest, source, size = stack.pop(), stack.pop(), stack.pop()
                cost = 3 + 3*((size+31)//32) + expand(dest, size)
                if op == 0x5e:
                    cost += expand(source, size)
                origin = memory if op == 0x5e else raw if op == 0x39 else data
                value = bytes(origin[source:source+size]).ljust(size, b'\0')
                if size:
                    memory[dest:dest+size] = value
                    mem = {'off': dest, 'data': '0x'+value.hex()}
            elif op == 0x35:
                offset = stack.pop()
                value = int.from_bytes(data[offset:offset+32].ljust(32, b'\0'), 'big')
                stack.append(value)
                cost, push = 3, [value]
            elif op in [0x36, 0x38, 0x58, 0x59, 0x5a]:
                cost = 2
                value = {0x36: len(data), 0x38: len(raw), 0x58: at, 0x59: len(memory), 0x5a: gas-cost}[op]
                stack.append(value)
                push = [value]
            elif op in [0x30, 0x32, 0x33, 0x34, 0x3a, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x48]:
                key = NAMES[op]
                if key not in env:
                    raise UnsupportedProgram('unanchored environment: '+key)
                cost, push = 2, [env[key]]
                stack.append(env[key])
            elif op in [0xf3, 0xfd]:
                offset, size = stack.pop(), stack.pop()
                cost = expand(offset, size)
                output = '0x'+memory[offset:offset+size].hex()
                reverted = op == 0xfd
            elif op != 0:
                raise UnsupportedProgram(f'unmodelled opcode {op:#x}')
            if gas < cost:
                raise OutOfGas('exceptional halt requires an OOG model')
            gas -= cost
            steps.append({'pc': at, 'cost': cost, 'op': NAMES[op], 'sub': None,
                          'ex': {'used': gas, 'push': [hex(v) for v in push], 'mem': mem, 'store': store}})
            if op in [0, 0xf3, 0xfd]:
                break
    except (IndexError, OverflowError) as exc:
        raise UnsupportedProgram('invalid model program') from exc
    # refund is the EIP-3529 counter before the one-fifth cap; a REVERT discards it and the writes.
    return {'code': code, 'ops': steps, 'refund': 0 if reverted else refund, 'writes': {} if reverted else written}, output, reverted


ENVIRONMENT = [0x30, 0x32, 0x33, 0x34, 0x3a, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x48]


def reported_environment(vm, environment):
    """The environment with each value a response's root steps push for an environment opcode.

Re-executing under it separates step semantics from the environment values themselves, which a
dedicated check (H15 for simulations) judges against the selected block."""
    env = dict(environment)
    try:
        code = bytes.fromhex(vm['code'][2:])
        ops = list(vm['ops'])
    except (KeyError, TypeError, ValueError):
        return env
    for op in ops:
        if not isinstance(op, dict) or not isinstance(op.get('ex'), dict) or type(op.get('pc')) is not int or not 0 <= op['pc'] < len(code):
            continue
        pushed = words(op['ex'].get('push'))
        if code[op['pc']] in ENVIRONMENT and pushed and len(pushed) == 1:
            env[NAMES[code[op['pc']]]] = pushed[0]
    return env


def store_words(store):
    """Numeric (key, val) of a store delta; None when absent or malformed. H21 owns its encoding."""
    try:
        return (int(store['key'],16),int(store['val'],16)) if isinstance(store,dict) else None
    except (KeyError,ValueError,TypeError):
        return None


def stack_window(opcode, stack):
    """Expected push of DUPn/SWAPn from the stack before it: the top n+1 words after execution, deepest first."""
    n=opcode-0x7f if opcode<0x90 else opcode-0x8f
    if len(stack)<n+(opcode>=0x90):
        return None
    if opcode<0x90:
        return stack[len(stack)-n:]+[stack[-n]]
    window=stack[len(stack)-n-1:]
    return [window[-1]]+window[1:-1]+[window[0]]


def same(a, b):
    """JSON equality, where unlike Python's true is not 1 and false is not 0."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(map(same, a, b))
    return type(a) is type(b) and a == b


def differences(actual, expected):
    """Compare mandatory semantics and optional mnemonics, never optional idx."""
    if not isinstance(actual, dict) or not isinstance(actual.get('ops'), list):
        return ['missing VM execution']
    errors = []
    if len(actual['ops']) != len(expected['ops']):
        errors.append(f'operation count {len(actual["ops"])} != {len(expected["ops"])}')
    for i, (got, want) in enumerate(zip(actual['ops'], expected['ops'])):
        if not isinstance(got, dict):
            errors.append(f'step {i} is not an object')
            continue
        for key in ['pc', 'cost', 'sub']:
            if not same(got.get(key), want[key]):
                errors.append(f'step {i} ({want["op"]}) {key}: expected {want[key]}, got {got.get(key)}')
        ex=got.get('ex')
        if not isinstance(ex,dict):
            errors.append(f'step {i} execution effects missing')
        else:
            for key in ['used','mem']:
                if not same(ex.get(key),want['ex'][key]):
                    errors.append(f'step {i} ({want["op"]}) {key}: expected {want["ex"][key]}, got {ex.get(key)}')
            if store_words(ex.get('store'))!=store_words(want['ex']['store']) or ex.get('store') is not None and store_words(ex['store']) is None:
                errors.append(f'step {i} ({want["op"]}) store: expected {want["ex"]["store"]}, got {ex.get("store")}')
            # Numeric equality belongs to execution semantics; minimal wire
            # encoding is independently checked by H21.
            try:
                valid=isinstance(ex.get('push'),list) and [int(v,16) for v in ex['push']]==[int(v,16) for v in want['ex']['push']]
            except (ValueError,TypeError):
                valid=False
            if not valid:errors.append(f'step {i} pushed stack values disagree with the model')
        if 'op' in got and got['op'] != want['op'] and {got['op'],want['op']} != {'DIFFICULTY','PREVRANDAO'}:
            errors.append(f'step {i} mnemonic disagrees with executing bytecode')
    return errors


CALLS = [0xf1, 0xf2, 0xf4, 0xfa]
COPIES = {0x37, 0x39, 0x3c, 0x3e, 0x5e}  # calldata, code, external code, return data, memory
MEMORY_RANGES = {0x51, 0x52, 0x53, *COPIES, *CALLS}
CREATES = [0xf0, 0xf5]
TERMINAL = [0x00, 0xf3, 0xfd, 0xff]
# Stack words each opcode consumes; its ex.push replaces them (DUPn: n in, n+1 out).
INPUTS = {**dict.fromkeys([0x00, 0x30, 0x32, 0x33, 0x34, 0x36, 0x38, 0x3a, 0x3d, *range(0x41, 0x49), 0x4a,
                           0x58, 0x59, 0x5a, 0x5b, *range(0x5f, 0x80), 0xfe], 0),
          **dict.fromkeys([0x15, 0x19, 0x31, 0x35, 0x3b, 0x3f, 0x40, 0x49, 0x50, 0x51, 0x54, 0x56, 0x5c, 0xff], 1),
          **dict.fromkeys([0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x0a, 0x0b, 0x10, 0x11, 0x12, 0x13, 0x14, 0x16,
                           0x17, 0x18, 0x1a, 0x1b, 0x1c, 0x1d, 0x20, 0x52, 0x53, 0x55, 0x57, 0x5d, 0xf3, 0xfd], 2),
          **dict.fromkeys([0x08, 0x09, 0x37, 0x39, 0x3e, 0x5e, 0xf0], 3),
          0x3c: 4, 0xf5: 4, 0xf1: 7, 0xf2: 7, 0xf4: 6, 0xfa: 6,
          **{op: op-0x7f for op in range(0x80, 0x90)}, **{op: op-0x8e for op in range(0x90, 0xa0)},
          **{op: op-0x9e for op in range(0xa0, 0xa5)}}


def words(push):
    try:
        return [int(v, 16) for v in push] if isinstance(push, list) else None
    except (ValueError, TypeError):
        return None


def returned(sub):
    """Whether a child frame's last operation is RETURN."""
    last = sub['ops'][-1]
    try:
        return isinstance(last, dict) and bytes.fromhex(sub['code'][2:])[last['pc']] == 0xf3
    except (ValueError, TypeError, KeyError, IndexError):
        return False


def moves_state_gas(op):
    """Whether an operation, or one in its subtrace, reports EIP-8037 state gas."""
    ex, sub = op.get('ex'), op.get('sub')
    return ('stateGasCost' in op or isinstance(ex, dict) and 'stateUsed' in ex
            or isinstance(sub, dict) and any(isinstance(o, dict) and moves_state_gas(o) for o in sub.get('ops') or []))


def leftover(sub):
    """Gas a child returns: its last operation's used if it ended normally, else 0."""
    last = sub['ops'][-1]
    ex = last.get('ex') if isinstance(last, dict) else None
    try:
        code = bytes.fromhex(sub['code'][2:])
        pc = last['pc']
    except (ValueError, TypeError, KeyError):
        return 0
    # Running off the code end stops normally; a synthetic STOP there is reported
    # separately by the child's own pc check.
    opcode = code[pc] if type(pc) is int and 0 <= pc < len(code) else 0
    size = 1+(opcode-0x5f if 0x60 <= opcode <= 0x7f else 0)
    ended = opcode in TERMINAL or pc+size >= len(code)
    return ex['used'] if isinstance(ex, dict) and ended and type(ex.get('used')) is int else 0


PRECOMPILES = range(0x01, 0x12)  # Prague precompile addresses, whose frames run no instruction.


def replay(vm, code):
    """Per operation, the operands it consumed from the stack reconstructed from earlier reported pushes
(None once that stack cannot be followed), and whether its DUPn/SWAPn push breaks the n+1-word window."""
    steps, stack = [], []  # stack is None once the reported stack effects cannot be followed.
    for op in vm['ops']:
        pc = op.get('pc') if isinstance(op, dict) else None
        if type(pc) is not int or not 0 <= pc < len(code):
            steps.append((None, False))
            continue
        opcode, ex = code[pc], op.get('ex')
        pushed = words(ex.get('push')) if isinstance(ex, dict) else None
        broken = False
        if 0x80 <= opcode <= 0x9f and pushed is not None:
            want = stack_window(opcode, stack) if stack is not None else None
            arity = opcode-0x7e if opcode < 0x90 else opcode-0x8e
            if len(pushed) != (len(want) if want is not None else arity) or want is not None and pushed != want:
                broken, pushed = True, None
        operands = None
        if stack is not None and pushed is not None and opcode in INPUTS and len(stack) >= INPUTS[opcode]:
            operands = stack[len(stack)-INPUTS[opcode]:][::-1]
            stack = stack[:len(stack)-INPUTS[opcode]]+pushed
        else:
            stack = None
        steps.append((operands, broken))
    return steps


def returned_size(sub):
    """Bytes a child frame returned: the size operand of its final RETURN or REVERT, 0 when it ended
otherwise (STOP, running off its code or an exceptional halt, which has ex null); None when the frame
ran no instruction or the operand cannot be reconstructed."""
    try:
        code = bytes.fromhex(sub['code'][2:])
        last = sub['ops'][-1]
    except (KeyError, TypeError, ValueError, IndexError):
        return None
    if not isinstance(last, dict):
        return None
    pc = last.get('pc')
    if not isinstance(last.get('ex'), dict) or type(pc) is not int or not 0 <= pc < len(code) or code[pc] not in [0xf3, 0xfd]:
        return 0
    operands = replay(sub, code)[-1][0]
    return operands[1] if operands else None


def call_mem_length(length, size, copied):
    """Whether a CALL-family mem length is the full output window or exactly the copied return data;
    with an unknown return length (None), any prefix of the window is a possible copy."""
    return length == size or (length == min(size, copied) if copied is not None else 0 <= length <= size)


def forwarded(available, cap=None):
    """Gas a CALL or CREATE makes available to its child: all but one 64th, capped by a CALL's gas operand."""
    gas = available - available//64
    return gas if cap is None else min(cap, gas)


def frameless_cost(previous, cost, used, cap, stipend):
    """Whether a CALL or CREATE that entered no frame reports as cost its static part plus the gas it
forwarded. A failed balance or depth precheck returns that gas at once, with a value call's stipend;
a creation address collision consumes it, so its static part is known only to lie within the gas."""
    static = previous-used+stipend
    if 0 <= static <= previous and cost == static+forwarded(previous-static, cap):
        return True
    if used != previous-cost:
        return False
    # Consumed: some remaining gas r after the static part gives cost == previous - r + forwarded(r).
    candidates = ([previous-cost+cap] if cap is not None else []) + list(range(64*(previous-cost), 64*(previous-cost)+64))
    return any(0 <= r <= previous and cost == previous-r+forwarded(r, cap) for r in candidates)


def local_invariants(vm):
    """Check mandatory local step relations even in programs containing calls.

Every step deducts its recorded cost; a call or creation that entered a child frame also receives
the child's unused gas, and one that entered none (result 0 and no executed sub) includes the gas it
forwarded in its cost. From Amsterdam a step's state gas cost leaves the reservoir and the execution
balance together, and a frame that moved state gas is left to the case's own expectations, since it
settles that gas on exit. An operation that halted exceptionally (ex null) has an implementation-defined
nonnegative cost, so none of these relations applies to it. DUPn and SWAPn push the top n+1 words,
deepest first, of the stack reconstructed from earlier pushes (arity only once it is lost). Operand
ranges come from the stack reconstructed from reported push words: MLOAD mem is the loaded word, and
CALL-family mem starts at the output offset and covers either the full output window or exactly the
bytes copied from the child's return data, null only when that choice is empty. Only a completed
SSTORE sets store, to its key and value operands. Dedicated models additionally derive costs and
effects independently of recorded values.
"""
    errors = []
    if not isinstance(vm, dict) or not isinstance(vm.get('ops'), list):
        return ['VM operations missing']
    try:
        code = bytes.fromhex(vm.get('code', '0x')[2:])
    except (ValueError, TypeError):
        return ['VM bytecode malformed']
    # A first operation rejected before execution is omitted: an undefined opcode, including the
    # designated invalid 0xFE, or one whose inputs underflow the empty stack.
    if code and not vm['ops'] and code[0] in INPUTS and code[0] != 0xfe and not INPUTS[code[0]]:
        return ['nonempty executing bytecode has no operations']
    previous, held = None, 0
    for i, (op, (operands, broken)) in enumerate(zip(vm['ops'], replay(vm, code))):
        if not isinstance(op, dict):
            errors.append(f'operation {i} malformed');continue
        pc, ex, sub = op.get('pc'), op.get('ex'), op.get('sub')
        if type(pc) is not int or pc < 0 or pc >= len(code):
            errors.append(f'operation {i} pc outside executing bytecode');continue
        opcode = code[pc]
        if 'op' in op and opcode in NAMES and op['op'] != NAMES[opcode] and not (opcode == 0x44 and op['op'] == 'DIFFICULTY'):
            errors.append(f'operation {i} mnemonic disagrees with bytecode')
        if sub is not None and (opcode not in CALLS+CREATES or not isinstance(ex, dict)):
            errors.append(f'operation {i} has a subtrace but entered no child frame')
        if broken:
            arity = opcode-0x7e if opcode < 0x90 else opcode-0x8e
            errors.append(f'operation {i} {NAMES[opcode]} push is not the top {arity} words after execution, deepest first')
        if isinstance(ex, dict):
            pushed = None if broken else words(ex.get('push'))
            used, cost = ex.get('used'), op.get('cost')
            # From Amsterdam a state charge draws the reservoir before the execution balance and a refill
            # returns to them, so the two balances together move by the two costs. Both members are absent
            # before the fork and when zero.
            state, reservoir = op.get('stateGasCost', 0), ex.get('stateUsed', 0)
            target = operands[1] if opcode in CALLS and operands else None
            if type(used) is not int or type(cost) is not int or used < 0 or cost < 0 or type(state) is not int or type(reservoir) is not int:
                errors.append(f'operation {i} gas is not a nonnegative integer')
            elif previous is not None and opcode in CALLS+CREATES:
                # A creation that RETURNs still pays the code deposit and exit checks,
                # which the child's steps do not show, so its returned gas is unknown here.
                # A frame that moved state gas settles it on exit, which its steps do not show either:
                # the case's own step expectations judge that.
                if isinstance(sub, dict) and isinstance(sub.get('ops'), list) and sub['ops'] and not (opcode in CREATES and returned(sub)) and not moves_state_gas(op) and used != previous-cost+leftover(sub):
                    errors.append(f'operation {i} post-step gas does not deduct its cost and return the child leftover')
                if not (isinstance(sub, dict) and sub.get('ops')) and pushed == [0] and (opcode in CREATES or operands and target not in PRECOMPILES):
                    cap = operands[0] if opcode in CALLS else None
                    stipend = 2300 if opcode in [0xf1, 0xf2] and operands[2] else 0
                    if not frameless_cost(previous, cost, used, cap, stipend):
                        errors.append(f'operation {i} entered no child frame, but its cost does not include the gas it forwarded')
            elif previous is not None and used+reservoir != previous+held-cost-state:
                errors.append(f'operation {i} post-step gas does not deduct this operation cost')
            if 0x60 <= opcode <= 0x7f:
                size = opcode-0x5f
                want = int.from_bytes(code[pc+1:pc+1+size].ljust(size, b'\0'), 'big')
                if pushed is None or len(pushed) != 1 or pushed[0] != want:
                    errors.append(f'operation {i} PUSH value disagrees with bytecode')
            mem = ex.get('mem')
            if opcode not in MEMORY_RANGES and mem is not None:
                errors.append(f'operation {i} reports memory for {NAMES.get(opcode, hex(opcode))}')
            if opcode in (0x52, 0x53) and operands:
                width = 32 if opcode == 0x52 else 1
                value = operands[1] % (1 << (8*width))
                if not same(mem, {'off': operands[0], 'data': '0x' + value.to_bytes(width, 'big').hex()}):
                    errors.append(f'operation {i} {NAMES[opcode]} mem is not the stored bytes at the destination')
            if opcode in COPIES and operands:
                offset, _, size = operands[-3:]
                data = mem.get('data') if isinstance(mem, dict) else None
                if not (mem is None if size == 0 else isinstance(data, str) and DATA.fullmatch(data)
                        and len(data) == 2 + 2*size and same(mem.get('off'), offset)):
                    errors.append(f'operation {i} copy mem is not the destination range')
            if opcode == 0x51:
                word = f'0x{pushed[0]:064x}' if pushed and len(pushed) == 1 else None
                if not isinstance(mem, dict) or mem.get('data') != word or operands and not same(mem.get('off'), operands[0]):
                    errors.append(f'operation {i} MLOAD mem is not the loaded word at its offset')
            if opcode in CALLS and operands:
                offset, size = operands[-2], operands[-1]
                if isinstance(sub, dict) and sub.get('ops'):
                    copied = returned_size(sub)
                else:  # No frame, or one that ran no instruction: only a precompile returns data then.
                    copied = None if target in PRECOMPILES else 0
                data = mem.get('data') if isinstance(mem, dict) else None
                if not (call_mem_length(0, size, copied) if mem is None else isinstance(data, str) and len(data) > 2
                        and len(data) % 2 == 0 and same(mem.get('off'), offset) and call_mem_length(len(data)//2-1, size, copied)):
                    errors.append(f'operation {i} call mem is neither the output window nor the copied return data')
            store = store_words(ex.get('store'))
            if opcode == 0x55 and (store is None or operands and list(store) != operands):
                errors.append(f'operation {i} SSTORE store is not its key and value operands')
            if opcode != 0x55 and ex.get('store') is not None:
                errors.append(f'operation {i} reports store, which only a completed SSTORE sets')
            previous, held = (used, reservoir) if type(used) is int and type(reservoir) is int else (None, 0)
        else:
            previous = None
            if ex is not None:
                errors.append(f'operation {i} execution effects are neither an object nor null')
            elif type(op.get('cost')) is not int or op['cost'] < 0:
                errors.append(f'operation {i} gas is not a nonnegative integer')
        if sub is not None:
            errors.extend(f'subtrace {i}: '+e for e in local_invariants(sub))
    return errors


QUANTITY = re.compile(r'0x(?:0|[1-9a-f][0-9a-f]*)')
DATA = re.compile(r'0x(?:[0-9a-f]{2})*')


def encoding_valid(ex):
    """Check a VM step's ex encoding: minimal quantities for push and store, integer offsets and even data for mem."""
    if ex is None:
        return True
    if not isinstance(ex, dict):
        return False
    push, store, mem = ex.get('push'), ex.get('store'), ex.get('mem')
    return (isinstance(push, list) and all(isinstance(v, str) and QUANTITY.fullmatch(v) for v in push)
            and (store is None or isinstance(store, dict) and all(
                isinstance(store.get(k), str) and QUANTITY.fullmatch(store[k]) for k in ['key', 'val']))
            and (mem is None or isinstance(mem, dict) and type(mem.get('off')) is int and mem['off'] >= 0
                 and isinstance(mem.get('data'), str) and DATA.fullmatch(mem['data']) is not None))
