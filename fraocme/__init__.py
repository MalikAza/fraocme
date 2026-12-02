r"""
A compact, testable framework for writing Advent of Code solutions in Python.

Fraocme gives you a project layout (`days/day_XX/`), a `Solver` base class,
a CLI that runs and times your solutions, and small toolboxes for the usual
puzzle shapes (grids, graphs, cycles, ranges, number theory, ...).

## Installation

```bash
pip install fraocme
```

## Getting started

```bash
fraocme create 1      # creates days/day_01/ (solution.py, input.txt, ...)
fraocme run 1         # runs both parts and prints answers with timings
```

Edit `days/day_01/solution.py`, paste your puzzle input in
`days/day_01/input.txt` (`example_input.txt` is used with
`--example`), then run it again.

## A minimal solver

Subclass `Solver` and implement `parse`, `part1` and `part2`:

>>> from fraocme import Solver
>>> from fraocme.parse import ints
>>> class Day1(Solver):
...     def parse(self, raw):
...         return ints(raw)
...     def part1(self, data):
...         return sum(data)
...     def part2(self, data):
...         return max(data)
>>> solver = Day1()
>>> data = solver.parse("10\n20\n30")
>>> solver.part1(data), solver.part2(data)
(60, 30)

Each part receives its own copy of the parsed data, so parts never interfere
with each other. Errors raised by a part are printed (with a traceback unless
`--no-traceback` is given) and the part returns `None`.

### Debugging

`Solver.debug` prints only when the day runs with `--debug`. Pass a callable
to skip the cost of building the message otherwise. Every `format_*` function
returns a string, so it composes with `debug`:

```python
self.debug("current value:", x)
self.debug(lambda: format_grid(grid))   # computed only with --debug
```

## Command line

```bash
fraocme create <day>            # scaffold days/day_XX (day between 1 and 25)
fraocme run <day>               # run one day
fraocme run <day> -p 1          # only part 1 (or 2)
fraocme run <day> --debug       # enable Solver.debug output
fraocme run <day> --example     # read example_input.txt, do not save stats
fraocme run <day> --no-traceback  # hide tracebacks on errors
fraocme run <day> --no-stats    # do not save timings
fraocme run --all               # run every day found in days/
fraocme stats [day]             # show saved timings (stats.json)
fraocme stats --best            # only the best times
fraocme stats --reset <day>     # reset a day (or --reset --all)
```

## Import rule

Import only from `fraocme` (`Solver`, `Runner`, `memoize_recursive`) or from
a single-level domain module. Modules starting with `_` are internal.

| Module | Use it for |
|---|---|
| `fraocme.parse` | turning raw input into lists, ints, sections, ranges, coordinates |
| `fraocme.ranges` | merging, intersecting and measuring integer ranges |
| `fraocme.sequences` | counting, chunking, windows, flattening |
| `fraocme.geometry` | distances, lines, polygons, rectangles |
| `fraocme.grid` | 2D grids, directions, pathfinding, regions |
| `fraocme.graph` | node/edge networks, path counting |
| `fraocme.cycle` | simulations that repeat, "run N billion steps" |
| `fraocme.math` | number theory and bit manipulation |
| `fraocme.profiling` | timers, decorators and saved statistics |
| `fraocme.ui` | colors and `format_*` helpers for debug output |
"""

from .core import Runner, Solver, memoize_recursive

__all__ = [
    "Runner",
    "Solver",
    "memoize_recursive",
]
