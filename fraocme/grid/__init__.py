"""
Grid module for 2D grid operations.

Provides a high-performance, immutable Grid[T] class with:
- Efficient structural sharing for mutations
- Lazy indexing for fast value lookups
- Neighbor queries with ring support
- Modern direction system
- Pathfinding algorithms (BFS, Dijkstra, A*)
- Region/connected component analysis
- Transformation operations (rotate, flip, transpose)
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
    print_grid,
    print_grid_animated,
    print_grid_animated_with_direction,
    print_grid_diff,
    print_grid_heatmap,
    print_grid_neighbors,
    print_grid_path,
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
    "print_grid",
    "print_grid_heatmap",
    "print_grid_path",
    "print_grid_diff",
    "print_grid_neighbors",
    "print_grid_animated",
    "print_grid_animated_with_direction",
]
