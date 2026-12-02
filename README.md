# Fraocme

[![Tests](https://github.com/MalikAza/fraocme/actions/workflows/test.yml/badge.svg)](https://github.com/MalikAza/fraocme/actions/workflows/test.yml)
[![Lint](https://github.com/MalikAza/fraocme/actions/workflows/lint.yml/badge.svg)](https://github.com/MalikAza/fraocme/actions/workflows/lint.yml)
[![Format](https://github.com/MalikAza/fraocme/actions/workflows/format.yml/badge.svg)](https://github.com/MalikAza/fraocme/actions/workflows/format.yml)
[![codecov](https://codecov.io/gh/MalikAza/fraocme/branch/main/graph/badge.svg)](https://codecov.io/gh/MalikAza/fraocme)

A compact, testable framework for writing Advent of Code solutions in Python:
project scaffolding, a `Solver` base class, debug helpers, timing and stats,
and toolboxes for grids, graphs, cycles, ranges and more.

**Documentation: <https://malikaza.github.io/fraocme/>**

## Installation

```bash
pip install fraocme
```

## Quick start

```bash
fraocme create 1    # creates days/day_01/ (solution.py, input.txt, ...)
fraocme run 1       # runs both parts with timings
```

```python
from fraocme import Solver
from fraocme.parse import ints

class Day1(Solver):
    def parse(self, raw: str) -> list[int]:
        return ints(raw)

    def part1(self, data: list[int]) -> int:
        self.debug("Processing", len(data), "numbers")  # shown with --debug
        return sum(data)

    def part2(self, data: list[int]) -> int:
        return max(data)
```

Import only from `fraocme` or from a domain module (`fraocme.parse`,
`fraocme.grid`, `fraocme.graph`, ...); modules starting with `_` are internal.

## Examples

Runnable examples live in [examples/](examples/README.md):
`cd examples && fraocme run 1 --debug`.

## Development

```bash
uv run --extra dev pytest      # tests, doctests and examples
uv run ruff check .            # lint
uv run ruff format .           # format
uv run --extra docs pdoc fraocme fraocme.parse fraocme.ranges fraocme.sequences \
  fraocme.geometry fraocme.grid fraocme.graph fraocme.cycle fraocme.math \
  fraocme.profiling fraocme.ui --docformat google -o site   # build the docs
```
