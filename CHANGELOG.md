# Changelog

All notable changes to the fraocme project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- `Grid.at(x, y)` is now `Grid.at(pos)` and `Grid.set(x, y, value)` is now `Grid.set(pos, value)`
- `Grid.get_neighbors` is renamed `Grid.neighbors`; `include_diagonals` now defaults to `False` (4 neighbors instead of 8)
- `flood_fill` and `find_regions` take a `(pos, value)` predicate, like `bfs`, `dijkstra`, `a_star` and `Grid.filter_positions`
- `Grid.from_ints` is renamed `Grid.from_digits`; `Grid.from_dense` is renamed `Grid.from_delimited`
- `Grid.from_delimited` (ex-`from_dense`): `delimiter=None` (default) splits on whitespace, a `str` is a literal separator, a compiled `re.Pattern` is a regex
- `Grid` constructors (`from_string`, `from_chars`, `from_digits`, `from_delimited`) and transformations (`transpose`, `rotate_*`, `flip_*`) are now defined in the class instead of being attached at import time

### Removed
- `Grid.__getitem__`: `grid[y][x]` no longer works, use `grid.at((x, y))` or `grid.data[y]`
- `Grid.get_neighbor_values`: use `[(p, grid.at(p)) for p in grid.neighbors(pos)]`
- Value shortcut for `flood_fill` / `find_regions` (`find_regions(grid, "#")`): use `lambda pos, value: value == "#"`
- `Grid.flood_fill` / `Grid.find_regions` methods: use the `flood_fill` / `find_regions` functions from `fraocme.grid.regions`
- `fraocme.grid.parser` and `fraocme.grid.transformations` modules

### Added
- CLI framework for Advent of Code solutions
  - `fraocme run <day>` - Run solutions for specific day(s)
  - `fraocme stats` - Display performance statistics
  - `fraocme create <day>` - Create new day solution template (days 1-25)
- Solver base class for implementing solutions
- Runner class for discovering and executing solvers
- Grid utilities for grid-based puzzles
- Color and formatting utilities for output
- Performance profiling (Timer, decorators, Stats)
- Comprehensive test suite (211 tests)
- Input/output parsing utilities
- Debug utilities with conditional output

### Features
- Support for Python 3.13+
- Zero external dependencies for core functionality
- Built-in testing utilities
- Semantic color output
- Performance benchmarking tools
- Code quality tools (Ruff for linting/formatting)

---

For more information, see the [README](README.md).
