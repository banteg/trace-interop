"""Check how a 30M unsigned Amsterdam storage call allocates gas.

Read a JSON-RPC response on stdin. "capped" means the client reserved the gas
above 2^24 for state changes. "lifted" means the full budget was available for
execution. The frame and all VM steps must match the same allocation.
"""
import argparse
import json
import sys
from copy import deepcopy
from pathlib import Path

from trace_interop.state_gas import TX_MAX_GAS_LIMIT, Frame, intrinsic

EVIDENCE = Path(__file__).resolve().parents[1] / 'evidence/2026-12-24/nethermind-16757'
CASE = 'trace_call/trace-call-amsterdam-state-gas'


def fixture(path):
    _, request, response = path.read_text().splitlines()
    return json.loads(request.removeprefix('>> ')), json.loads(response.removeprefix('<< '))['result']


REQUEST, REFERENCE = fixture(EVIDENCE / 'original.io')
LIMIT = int(REQUEST['params'][0]['gas'], 16)


def expected(limit, capped):
    """Keep the flat trace's instructions and effects fixed. Recompute every balance."""
    result = deepcopy(REFERENCE)
    frame, = result['trace']
    budget = min(limit, TX_MAX_GAS_LIMIT) if capped else limit
    gas = Frame(budget - intrinsic(REQUEST['params'][0]['input'], creation=False),
                limit - budget, kind='call')
    frame['action'].update(gas=hex(gas.entry), stateGasReservoir=hex(gas.baseline))
    for op in result['vmTrace']['ops']:
        gas.charge(op['cost'])
        gas.state_charge(op.get('stateGasCost', 0))
        op['ex']['used'] = gas.gas
        if gas.reservoir:
            op['ex']['stateUsed'] = gas.reservoir
        else:
            op['ex'].pop('stateUsed', None)
    frame['result'].update(gasUsed=hex(gas.used), stateGasUsed=hex(gas.state))
    return result


def execution_cap_mode(result, limit=LIMIT):
    """Below the cap, the two allocations coincide and reveal no client preference."""
    if result == expected(limit, capped=False):
        return 'lifted' if limit > TX_MAX_GAS_LIMIT else 'below cap'
    if limit > TX_MAX_GAS_LIMIT and result == expected(limit, capped=True):
        return 'capped'
    raise ValueError('frame and VM steps must match one gas allocation throughout the call')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--request', action='store_true', help='print the 30M JSON-RPC request')
    args = parser.parse_args()
    if args.request:
        print(json.dumps(REQUEST))
    else:
        try:
            reply = json.load(sys.stdin)
            if not isinstance(reply, dict) or 'error' in reply or 'result' not in reply:
                raise ValueError('expected a successful JSON-RPC response on stdin')
            print(execution_cap_mode(reply['result']))
        except ValueError as exc:
            parser.error(str(exc))
