r"""
Immutable 2D grids, directions, pathfinding and regions.

`Grid[T]` holds any value type. Every change returns a new grid and reuses the
unchanged rows (structural sharing); `find()` builds a value index lazily on
first use.

## When to use

Any puzzle on a map: mazes, garden plots, game of life, robot movement.

## Typical AoC example

Shortest path through a maze:

>>> from fraocme.grid import CARDINALS, Grid, bfs
>>> grid = Grid.from_chars("S..\n.#.\n..E")
>>> path = bfs(
...     grid,
...     start=grid.find_first("S"),
...     end=grid.find_first("E"),
...     is_walkable=lambda pos, value: value != "#",
...     directions=CARDINALS,
... )
>>> path.length
5
>>> path.cost
4

## Position convention

Positions are `(x, y)`: `x` is the column (grows to the right), `y` the row
(grows downward). Read a cell with `grid.at((x, y))`; raw rows are
`grid.data[y]`.

```text
     x=0 x=1 x=2
y=0   1   2   3
y=1   4   5   6
y=2   7   8   9      (1, 1) is the center cell, value 5
```

## Building and reading

>>> grid = Grid.from_digits("123\n456\n789")
>>> grid.at((1, 1))
5
>>> grid.dimensions
(3, 3)
>>> grid.find(5)
[(1, 1)]

Constructors: `from_string`, `from_chars`, `from_digits`, `from_delimited`.
Useful reads: `find`, `find_first`, `in_bounds`, `map`, `filter_positions`.

## Neighbors and directions

`neighbors(pos)` returns the 4 cardinal neighbors; pass `include_diagonals=True`
for 8 and `ring=2` for the next ring. Positions out of bounds are skipped.

>>> grid.neighbors((1, 1))
[(0, 1), (1, 0), (1, 2), (2, 1)]
>>> from fraocme.grid import NORTH, turn_right
>>> grid.neighbor((1, 1), NORTH)
(1, 0)
>>> turn_right(NORTH).name
'east'

## Immutable updates and transformations

>>> grid.set((1, 1), 0).at((1, 1)), grid.at((1, 1))
(0, 5)
>>> grid.bulk_set({(0, 0): 9, (2, 2): 9}).at((2, 2))
9

`rotate_90`, `rotate_180`, `rotate_270`, `flip_horizontal`, `flip_vertical`
and `transpose` also return new grids.

## Pathfinding: which one?

- `bfs`: every step costs 1. Mazes and small or medium grids.
- `dijkstra`: step costs vary and you have no heuristic.
- `a_star`: varying costs plus an admissible heuristic; usually the fastest on
  large grids.

Heuristics come from `fraocme.geometry`: `manhattan_distance` for 4-way moves,
`chebyshev_distance` for 8-way moves. Weighted searches take a
`cost_fn(src, src_value, dst, dst_value)`; return `float("inf")` for walls.

```python
path = a_star(
    grid, start=start, end=end,
    heuristic=manhattan_distance,
    cost_fn=lambda src, sv, dst, dv: 1 if dv != "#" else float("inf"),
    directions=CARDINALS,
)
```

## Regions

>>> from fraocme.grid import find_regions, flood_fill
>>> maze = Grid.from_chars("..#\n..#\n##.")
>>> flood_fill(maze, (0, 0), lambda pos, value: value == ".").size
4
>>> len(find_regions(maze, lambda pos, value: value == "."))
2

A `Region` also exposes `positions` and `bounds`.

## Display

`format_grid`, `format_grid_heatmap`, `format_grid_path`, `format_grid_diff`
and `format_grid_neighbors` return strings for `Solver.debug`; `str(grid)` is
`format_grid(grid)`. `animate_grid` and `animate_grid_with_direction` play in
the terminal instead.
"""

from fraocme.geometry import Position

from ._core import Grid
from ._directions import (
    ALL_DIRECTIONS,
    CARDINALS,
    DIAGONALS,
    EAST,
    NORTH,
    NORTHEAST,
    NORTHWEST,
    SOUTH,
    SOUTHEAST,
    SOUTHWEST,
    WEST,
    Direction,
    direction_from_delta,
    opposite,
    turn_left,
    turn_right,
)
from ._pathfinding import (
    Path,
    a_star,
    bfs,
    dijkstra,
)
from ._printer import (
    animate_grid,
    animate_grid_with_direction,
    format_grid,
    format_grid_diff,
    format_grid_heatmap,
    format_grid_neighbors,
    format_grid_path,
)
from ._regions import Region, find_regions, flood_fill

__all__ = [
    # Core
    "Grid",
    "Position",
    # Directions
    "Direction",
    "NORTH",
    "SOUTH",
    "EAST",
    "WEST",
    "NORTHEAST",
    "SOUTHEAST",
    "SOUTHWEST",
    "NORTHWEST",
    "CARDINALS",
    "DIAGONALS",
    "ALL_DIRECTIONS",
    "turn_left",
    "turn_right",
    "opposite",
    "direction_from_delta",
    # Pathfinding
    "Path",
    "bfs",
    "dijkstra",
    "a_star",
    # Regions
    "Region",
    "flood_fill",
    "find_regions",
    # Printers
    "format_grid",
    "format_grid_heatmap",
    "format_grid_path",
    "format_grid_diff",
    "format_grid_neighbors",
    "animate_grid",
    "animate_grid_with_direction",
]
