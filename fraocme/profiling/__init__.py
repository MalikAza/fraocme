"""
Timing tools and saved statistics.

## When to use

The runner already times each part and `fraocme run` saves the results to
`stats.json` (see `Stats`; show them with `fraocme stats`). Use `Timer`,
`@timed` and `@benchmark` to measure something inside a solution.

## Typical AoC example

>>> from fraocme.profiling import Timer
>>> timer = Timer().start()
>>> total = sum(range(1000))
>>> elapsed_ms = timer.stop()
>>> elapsed_ms >= 0
True

`@timed` prints one execution time; `@benchmark(iterations=100)` prints
average, min and max over several runs:

```python
from fraocme.profiling import benchmark, timed

@timed
def part1(data): ...

@benchmark(iterations=50)
def hot_loop(data): ...
```
"""

from ._stats import Stats
from ._timer import Timer, benchmark, timed

# TODO : memory profiler?

__all__ = [
    "Stats",
    "Timer",
    "benchmark",
    "timed",
]
