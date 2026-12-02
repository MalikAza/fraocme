"""
Cycle detection for repeating simulations.

## When to use

"Simulate one billion steps": if the state repeats, you only need to simulate
until the first repeat and skip ahead with modular arithmetic. States must be
hashable (tuples, strings, frozensets, ints).

## Typical AoC example

>>> from fraocme.cycle import find_cycle, get_state_at_iteration
>>> step = lambda x: (x + 1) if x < 4 else 2   # 0 1 2 3 4 2 3 4 ...
>>> start, length, state = find_cycle(0, step)
>>> start, length
(2, 3)
>>> get_state_at_iteration(0, step, 1_000_000_000_000)
4

## Which function?

| Need | Function |
|---|---|
| where the cycle starts, how long it is | `find_cycle` (low memory) |
| same, plus every visited state | `find_cycle_with_history` |
| the state after N steps, N huge | `get_state_at_iteration` |
| simulate until a state repeats | `simulate_until_repeat` |
| cycle in an existing list | `detect_cycle_in_sequence` |

The `format_*` functions return strings for `Solver.debug`.
"""

from ._analysis import (
    detect_cycle_in_sequence,
    find_cycle,
    find_cycle_with_history,
    get_state_at_iteration,
    simulate_until_repeat,
)
from ._printer import (
    format_cycle_history,
    format_cycle_result,
    format_history_table,
    format_iteration_lookup,
    format_repeat_result,
    format_state_at_target,
)

__all__ = [
    # analysis
    "find_cycle",
    "find_cycle_with_history",
    "get_state_at_iteration",
    "simulate_until_repeat",
    "detect_cycle_in_sequence",
    # Printers
    "format_cycle_result",
    "format_cycle_history",
    "format_repeat_result",
    "format_iteration_lookup",
    "format_history_table",
    "format_state_at_target",
]
