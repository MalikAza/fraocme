r"""
Turn raw puzzle input into Python values.

## When to use

Start of every solution: `Solver.parse(raw)` is usually one call to one of
these helpers. Input is stripped first, so a trailing newline is harmless.

## Typical AoC example

A puzzle gives a list of ranges, then coordinates:

>>> from fraocme.parse import coordinates, ints, lines, ranges, sections
>>> raw = "1-5,10-15\n\n3,4\n7,8"
>>> head, tail = sections(raw)
>>> ranges(head)
[(1, 5), (10, 15)]
>>> coordinates(tail)
[(3, 4), (7, 8)]
>>> ints("4\n8\n15")
[4, 8, 15]

## Which parser?

| Input shape | Parser |
|---|---|
| blocks separated by blank lines | `sections` |
| one string per line | `lines` |
| one integer per line | `ints` |
| digit/character grid rows | `char_lines` |
| `a-b,c-d` ranges | `ranges` |
| `x,y` pairs | `coordinates` |
| anything else | `mapped(raw, line_parser)` |
| `key: v1 v2` graphs | `fraocme.graph.parse_adjacency_list` |
"""

from typing import Callable, TypeVar

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")


# ─────────────────────────────────────────────────────────
# Basic parsers
# ─────────────────────────────────────────────────────────
def sections(raw: str) -> list[str]:
    r"""Parse input as list of blocks (separated by blank lines).

    Example:
        >>> raw = "block 1, 0\nblock 1, 1\n\nblock 2, 0\nblock 2, 1"
        >>> sections(raw)
        ['block 1, 0\nblock 1, 1', 'block 2, 0\nblock 2, 1']
    """
    return [block.strip() for block in raw.strip().split("\n\n")]


def lines(raw: str) -> list[str]:
    r"""Parse input as list of strings (one per line).

    Example:
        >>> lines("abc\ndef\n")
        ['abc', 'def']
    """
    return raw.strip().split("\n")


def ints(raw: str) -> list[int]:
    r"""
    Parse input as list of integers (one per line).

    Example:
        >>> ints("42\n100\n-5")
        [42, 100, -5]
    """
    return [int(line) for line in lines(raw)]


def char_lines(raw: str, as_int: bool = True) -> list[list[int]] | list[list[str]]:
    r"""
    Parse input where each line is converted to a list of individual digits.
    Use if all rows haven't the same length.
    Prefer Grid.from_digits() if all rows have the same length.

    Args:
        as_int: If True, returns integers; if False, returns strings (default: True)

    Example:
        >>> raw = "1234521\n67890\n11111"
        >>> char_lines(raw)
        [[1, 2, 3, 4, 5, 2, 1], [6, 7, 8, 9, 0], [1, 1, 1, 1, 1]]
        >>> char_lines(raw, as_int=False)[1]
        ['6', '7', '8', '9', '0']
    """
    if as_int:
        return [[int(digit) for digit in line] for line in lines(raw)]
    return [[digit for digit in line] for line in lines(raw)]


# ─────────────────────────────────────────────────────────
# Range parser
# ─────────────────────────────────────────────────────────


def ranges(
    raw: str,
    range_delimiter: str = "-",
    entry_delimiter: str = ",",
) -> list[tuple[int, int]]:
    """
    Parse input as list of integer ranges.
    Args:
        range_delimiter: Separator between start and end of range (default: "-")
        entry_delimiter: Separator between different ranges (default: ",")

    Example:
        >>> ranges("1-5,10-15,20-25")
        [(1, 5), (10, 15), (20, 25)]
    """
    return [
        tuple(map(int, entry.strip().split(range_delimiter)))
        for entry in raw.strip().split(entry_delimiter)
    ]


# ─────────────────────────────────────────────────────────
# Coordinate parsers
# ─────────────────────────────────────────────────────────
def coordinates(
    raw: str,
    delimiter: str = ",",
    value_type: Callable[[str], T] = int,
    coord_delimiter: str | None = None,
) -> list[tuple[T, ...]]:
    r"""
    Parse input as list of coordinate tuples (supports n-dimensional coordinates).

    Args:
        raw: Raw input string with coordinates
        delimiter: Separator between coordinate values within
            a coordinate (default: ",")
        value_type: Function to parse coordinate values (default: int)
        coord_delimiter: Separator between coordinates. If None,
            each line is a coordinate. Use " " or other separator
            for inline coordinates like "x-y x-y x-y"

    Example:
        2D, one coordinate per line (default):

        >>> coordinates("10,20\n30,40\n50,60")
        [(10, 20), (30, 40), (50, 60)]

        3D:

        >>> coordinates("1,2,3\n4,5,6")
        [(1, 2, 3), (4, 5, 6)]

        Float coordinates:

        >>> coordinates("1.5,2.5\n3,4", value_type=float)
        [(1.5, 2.5), (3.0, 4.0)]

        Space-separated inline coordinates:

        >>> coordinates("1,2 3,4 5,6", coord_delimiter=" ")
        [(1, 2), (3, 4), (5, 6)]

        Dash notation inline:

        >>> coordinates("1-2 3-4 5-6", delimiter="-", coord_delimiter=" ")
        [(1, 2), (3, 4), (5, 6)]
    """
    result: list[tuple[T, ...]] = []

    if coord_delimiter is None:
        # Each line is a coordinate
        for line in lines(raw):
            values = tuple(value_type(v.strip()) for v in line.split(delimiter))
            result.append(values)
    else:
        # Coordinates are inline, separated by coord_delimiter
        all_coords = raw.strip().split(coord_delimiter)
        for coord_str in all_coords:
            coord_str = coord_str.strip()
            if coord_str:  # Skip empty strings
                values = tuple(
                    value_type(v.strip()) for v in coord_str.split(delimiter)
                )
                result.append(values)

    return result


# ─────────────────────────────────────────────────────────
# Custom line parser
# ─────────────────────────────────────────────────────────
def mapped(raw: str, line_parser: Callable[[str], T]) -> list[T]:
    r"""
    Parse each line with a custom parser function.

    Args:
        raw: Raw input string
        line_parser: Function to parse each line

    Example:
        >>> def parse_coords(line):
        ...     x, y = line.split(",")
        ...     return (int(x), int(y))
        >>> mapped("1,2\n3,4", parse_coords)
        [(1, 2), (3, 4)]

        For complex formats like "x=10, y=20", use a regex:

        >>> import re
        >>> def parse_named(line):
        ...     return tuple(int(n) for n in re.findall(r"-?\d+", line))
        >>> mapped("x=10, y=20, z=30\nx=40, y=50, z=60", parse_named)
        [(10, 20, 30), (40, 50, 60)]
    """
    return [line_parser(line) for line in lines(raw)]


__all__ = [
    "sections",
    "lines",
    "ints",
    "char_lines",
    "ranges",
    "coordinates",
    "mapped",
]
