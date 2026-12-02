# Changelog

All notable changes to the fraocme project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Documentation site generated with `pdoc` (new `docs` extra) and published to GitHub Pages by `.github/workflows/docs.yml` on pushes to `main`; each public module docstring is now the guide of its domain
- Examples in docstrings are runnable doctests (`pytest` runs them with `--doctest-modules`) and every example day runs in CI (`tests/test_examples.py`)

### Changed
- `Grid.at(x, y)` is now `Grid.at(pos)` and `Grid.set(x, y, value)` is now `Grid.set(pos, value)`
- `Grid.get_neighbors` is renamed `Grid.neighbors`; `include_diagonals` now defaults to `False` (4 neighbors instead of 8)
- `flood_fill` and `find_regions` take a `(pos, value)` predicate, like `bfs`, `dijkstra`, `a_star` and `Grid.filter_positions`
- `Grid.from_ints` is renamed `Grid.from_digits`; `Grid.from_dense` is renamed `Grid.from_delimited`
- `Grid.from_delimited` (ex-`from_dense`): `delimiter=None` (default) splits on whitespace, a `str` is a literal separator, a compiled `re.Pattern` is a regex
- `Grid` constructors (`from_string`, `from_chars`, `from_digits`, `from_delimited`) and transformations (`transpose`, `rotate_*`, `flip_*`) are now defined in the class instead of being attached at import time
- Import rule: examples, README and docs import only from `fraocme` or from a single-level domain module (`fraocme.parse`, `fraocme.grid`, ...); the internal files of `core`, `grid`, `graph`, `cycle`, `math`, `profiling` and `ui` are now private (`fraocme.grid._core`, `fraocme.ui._printer`, ...)
- `fraocme.grid` now also exports `format_grid`, `format_grid_heatmap`, `format_grid_path`, `format_grid_diff`, `format_grid_neighbors`, `animate_grid`, `animate_grid_with_direction`, `flood_fill` and `find_regions`; `fraocme.graph` exports `Graph`; `fraocme.ui` exports `format_row_stats`, `format_dict_row`, `format_dict_head` and `format_max_in_rows`
- `manhattan_distance`, `chebyshev_distance`, `euclidean_distance` and `squared_euclidean_distance` now live in `fraocme.geometry`, together with the former `fraocme.common.coordinate_utils` functions and `Position` (still exported by `fraocme.grid`)
- `char_lines` and `subtract_interval` are now listed in the public `__all__` of `fraocme.parse` and `fraocme.ranges`
- `fraocme.ranges` / `fraocme.parse.ranges`: the module and the parser function share a name, so the root `fraocme` never re-exports domain names
- Display convention: every public display function returns a `str` instead of printing (`format_*`), so it composes with f-strings and `self.debug(...)`; animations that play in the terminal are `animate_*`. No `print_*` is exported any more. Renamed, without aliases:

  | Old name | New name |
  |---|---|
  | `print_grid`, `print_grid_heatmap`, `print_grid_path`, `print_grid_diff`, `print_grid_neighbors` (`fraocme.grid`) | `format_grid`, `format_grid_heatmap`, `format_grid_path`, `format_grid_diff`, `format_grid_neighbors` |
  | `print_grid_animated`, `print_grid_animated_with_direction` (`fraocme.grid`) | `animate_grid`, `animate_grid_with_direction` (still return `None`) |
  | `print_ranges` (`fraocme.ranges`) | `format_ranges` |
  | `print_header`, `print_section`, `print_row_stats`, `print_dict_row`, `print_dict_head`, `print_max_in_rows` (`fraocme.ui`) | `format_header`, `format_section`, `format_row_stats`, `format_dict_row`, `format_dict_head`, `format_max_in_rows` |

  The text each function returns is identical to what it used to print; wrap the call in `print(...)` to display it. The only visible difference is that `self.debug(lambda: print_x(...))` no longer emits a stray blank line after the block.
- `str(grid)` now renders the grid (same as `format_grid(grid)` with default options) instead of a one-line summary; `repr(grid)` is unchanged
- `format_grid_neighbors` (ex-`print_grid_neighbors`): `include_diagonals` now defaults to `False`, like `Grid.neighbors`

### Fixed
- `format_row_stats` raised `type object 'c' has no attribute 'underline'` (swallowed by `Solver.debug`): `c.underline` now exists
- `examples/days/day_102` passed the highlighted region where `format_grid` expects the separator

### Removed
- `fraocme/grid/README.md`, `tests/README.md` and the per-day READMEs of `examples/`: their content moved to the module docstrings; `README.md` is shorter and `examples/README.md` is an index
- `tests` command (`fraocme.test_runner`): run the tests with `uv run --extra dev pytest`
- `fraocme.examples` is no longer part of the installed package: examples moved to `examples/` at the repository root (run with `cd examples && fraocme run <day>`)
- `Grid.__getitem__`: `grid[y][x]` no longer works, use `grid.at((x, y))` or `grid.data[y]`
- `Grid.get_neighbor_values`: use `[(p, grid.at(p)) for p in grid.neighbors(pos)]`
- Value shortcut for `flood_fill` / `find_regions` (`find_regions(grid, "#")`): use `lambda pos, value: value == "#"`
- `Grid.flood_fill` / `Grid.find_regions` methods: use the `flood_fill` / `find_regions` functions from `fraocme.grid`
- `fraocme.grid.parser` and `fraocme.grid.transformations` modules
- `fraocme.common` is dissolved:

  | Old path | New path |
  |---|---|
  | `fraocme.common.parser` | `fraocme.parse` |
  | `fraocme.common.range_utils`, `fraocme.common.types.RangeMode`, `fraocme.common.printer.print_ranges` | `fraocme.ranges` |
  | `fraocme.common.sequence_utils` | `fraocme.sequences` |
  | `fraocme.common.coordinate_utils` | `fraocme.geometry` |
  | `fraocme.common.decorators.memoize_recursive` | `fraocme` (root) |
  | `fraocme.common.printer.print_row_stats`, `print_dict_row`, `print_dict_head`, `print_max_in_rows` | `fraocme.ui` |

- `manhattan_distance` and `chebyshev_distance` from `fraocme.grid`, `euclidean_distance` and `squared_euclidean_distance` from `fraocme.math`: import them from `fraocme.geometry`
- Root re-exports `Stats`, `Timer` (use `fraocme.profiling`) and `Colors`, `c`, `print_header`, `print_section` (use `fraocme.ui`); the root now exports only `Solver`, `Runner` and `memoize_recursive`
- Public access to the internal files `fraocme.<domain>.<file>` (`core.runner`, `grid.core`, `grid.printer`, `graph.parser`, `cycle.analysis`, `profiling.timer`, `ui.colors`, ...): use `fraocme.<domain>`
- `fraocme.grid.types` and `fraocme.graph.types` modules (`Position` is in `fraocme.geometry`, `Graph` in `fraocme.graph`)
- `fraocme.math.geometry` module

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
