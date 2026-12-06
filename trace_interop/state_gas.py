"""Two-dimensional gas from Amsterdam for the probe programs, counted from the EIPs alone.

EIP-8037 meters state creation in a second dimension: a frame holds its execution gas and a state
reservoir; a state charge draws the reservoir first and spills into execution gas, and a refill
credits the execution gas that a spill took before the reservoir. EIP-8038 supplies the access and
write costs and EIP-2780 the intrinsic gas. The model runs straight-line programs of PUSH, POP,
MSTORE, SSTORE, CREATE, STOP, RETURN and REVERT whose storage starts empty, as in a creation.
"""
CPSB = 1530
STORAGE_SET, NEW_ACCOUNT = 64*CPSB, 120*CPSB
TX_MAX_GAS_LIMIT = 1 << 24
TX_BASE_COST, TX_VALUE_COST, COLD_ACCOUNT_ACCESS, CREATE_ACCESS = 12000, 6000, 3000, 12000
COLD_STORAGE_ACCESS, WARM_ACCESS, STORAGE_WRITE = 2100, 100, 10000
CODE_HASH_WORD, INITCODE_WORD = 6, 2
NAMES = {0x00: 'STOP', 0x50: 'POP', 0x52: 'MSTORE', 0x55: 'SSTORE', 0x5f: 'PUSH0', 0xf0: 'CREATE', 0xf3: 'RETURN', 0xfd: 'REVERT',
         **{0x5f+n: f'PUSH{n}' for n in range(1, 33)}}


class OutOfGas(Exception):
    pass


def words(size):
    return (size+31)//32


def intrinsic(data, creation, value=0):
    """EIP-2780: the sender, then the deployment access and initcode words, or the recipient touch and the
    value transfer to another account, and the calldata."""
    payload = bytes.fromhex(data[2:])
    target = CREATE_ACCESS + INITCODE_WORD*words(len(payload)) if creation else COLD_ACCOUNT_ACCESS + (TX_VALUE_COST if value else 0)
    return TX_BASE_COST + target + sum(4 if b == 0 else 16 for b in payload)


class Frame:
    def __init__(self, gas, reservoir, spilled=0):
        self.gas, self.reservoir, self.spilled = gas, reservoir, spilled
        self.entry, self.baseline, self.prepaid = gas, reservoir, spilled
        self.state, self.memory, self.ops, self.children = 0, 0, [], []
        self.error = self.output = None

    def charge(self, amount):
        if amount > self.gas:
            raise OutOfGas
        self.gas -= amount

    def state_charge(self, amount):
        taken = min(self.reservoir, amount)
        self.charge(amount-taken)
        self.reservoir -= taken
        self.spilled += amount-taken
        self.state += amount

    def refill(self, amount):
        back = min(self.spilled, amount)
        self.gas += back
        self.spilled -= back
        self.reservoir += amount-back
        self.state -= amount

    def expand(self, end):
        """Memory expansion to `end` bytes."""
        cost = lambda n: 3*n + n*n//512
        grown = max(self.memory, words(end))
        self.charge(cost(grown)-cost(self.memory))
        self.memory = grown

    @property
    def used(self):
        """Execution gas alone: what left the execution balance, less the state charges it funded."""
        return self.entry - self.gas - (self.spilled - self.prepaid)


def run(code, frame):
    """Execute `code` in `frame`. A reverted frame keeps its execution charges and restores its state gas."""
    code, pc, stack, memory, storage = bytes.fromhex(code), 0, [], bytearray(), {}

    def step(op, state=0):
        # The execution cost leaves out what a state charge drew from, or a refill returned to, the execution balance.
        frame.ops.append({'pc': pc, 'op': NAMES[op], 'cost': before - frame.gas - (frame.spilled - spilled), 'state': state,
                          'used': frame.gas, 'reservoir': frame.reservoir})
    while True:
        op = code[pc] if pc < len(code) else 0x00
        before, spilled = frame.gas, frame.spilled
        size = 0
        if 0x5f <= op <= 0x7f:
            size = op-0x5f
            frame.charge(3 if size else 2)
            stack.append(int.from_bytes(code[pc+1:pc+1+size], 'big'))
        elif op == 0x50:
            frame.charge(2)
            stack.pop()
        elif op == 0x52:
            offset, value = stack.pop(), stack.pop()
            frame.charge(3)
            frame.expand(offset+32)
            memory.extend(bytes(max(0, offset+32-len(memory))))
            memory[offset:offset+32] = value.to_bytes(32, 'big')
        elif op == 0x55:
            key, value = stack.pop(), stack.pop()
            current = storage.get(key, 0)
            frame.charge(WARM_ACCESS if key in storage else COLD_STORAGE_ACCESS)
            charged = 0
            if value != current and current == 0:
                frame.charge(STORAGE_WRITE)
                frame.state_charge(STORAGE_SET)
                charged = STORAGE_SET
            elif value == 0 and current != 0:
                frame.refill(STORAGE_SET)
                charged = -STORAGE_SET
            storage[key] = value
            step(op, charged)
            pc += 1
            continue
        elif op == 0xf0:
            value, offset, length = stack.pop(), stack.pop(), stack.pop()
            assert value == 0
            frame.charge(CREATE_ACCESS + INITCODE_WORD*words(length))
            frame.expand(offset+length)
            charged = before - frame.gas
            frame.state_charge(NEW_ACCOUNT)
            forwarded = frame.gas - frame.gas//64
            frame.gas -= forwarded
            child = Frame(forwarded, frame.reservoir)
            frame.children.append(child)
            run(bytes(memory[offset:offset+length]).hex(), child)
            frame.gas += child.gas
            frame.reservoir = child.reservoir
            if child.error:
                frame.refill(NEW_ACCOUNT)
            else:
                frame.spilled += child.spilled
                frame.state += child.state
                moved = min(frame.reservoir, frame.spilled)
                frame.gas += moved
                frame.reservoir -= moved
                frame.spilled -= moved
            stack.append(0 if child.error else 1)
            frame.ops.append({'pc': pc, 'op': NAMES[op], 'cost': charged + forwarded, 'state': NEW_ACCOUNT,
                              'used': frame.gas, 'reservoir': frame.reservoir, 'child': child})
            pc += 1
            continue
        elif op in (0x00, 0xf3, 0xfd):
            if op != 0x00:
                offset, length = stack.pop(), stack.pop()
                frame.expand(offset+length if length else 0)
                frame.output = bytes(memory[offset:offset+length]).ljust(length, b'\0')
            step(op)
            if op == 0xfd:
                # EIP-8037: the state gas returns to the frame's baseline, and what it drew from execution gas comes back.
                frame.error = 'Reverted'
                frame.gas += frame.spilled - frame.prepaid
                frame.spilled, frame.reservoir, frame.state = frame.prepaid, frame.baseline, 0
            elif op == 0xf3:
                frame.charge(CODE_HASH_WORD*words(len(frame.output)))
                frame.state_charge(CPSB*len(frame.output))
            return frame
        else:
            raise ValueError(f'unsupported opcode {op:#x}')
        step(op)
        pc += 1+size


def creation(gas, initcode, capped):
    """The root frame of an unsigned creation with `gas`: EIP-8037's split of the gas, capped at the
    transaction limit or lifted as eth_call may, then the new account charged before the frame."""
    available = gas - intrinsic('0x'+initcode, True)
    left = min(TX_MAX_GAS_LIMIT - intrinsic('0x'+initcode, True), available) if capped else available
    setup = Frame(left, available-left)
    setup.state_charge(NEW_ACCOUNT)
    return run(initcode, Frame(setup.gas, setup.reservoir, setup.spilled))
