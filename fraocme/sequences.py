"""
Small helpers for lists and other sequences.

## When to use

Counting, comparing neighbours, splitting into pieces. These mirror the
standard library on purpose (`frequencies` is a `Counter`, `pairwise` is
`itertools.pairwise`) to keep the AoC vocabulary in one place.

## Typical AoC example

Count how often a window of three increases:

>>> from fraocme.sequences import frequencies, windows
>>> depths = [199, 200, 208, 210, 200, 207]
>>> sums = [sum(w) for w in windows(depths, 3)]
>>> sums
[607, 618, 618, 617]
>>> frequencies("mississippi")
{'m': 1, 'i': 4, 's': 4, 'p': 2}
"""

from collections import Counter
from typing import Sequence, TypeVar

T = TypeVar("T")


def frequencies(data: Sequence[T]) -> dict[T, int]:
    """
    Count occurrences of each element.

    Example:
        >>> frequencies(["a", "b", "a", "c", "a", "b"])
        {'a': 3, 'b': 2, 'c': 1}
    """
    return dict(Counter(data))


def all_equal(data: Sequence[T]) -> bool:
    """
    Check if all elements in the sequence are the same.

    Example:
        >>> all_equal([1, 1, 1, 1])
        True
        >>> all_equal([1, 2, 1, 1])
        False
        >>> all_equal([])
        True
        >>> all_equal([42])
        True
    """
    return len(set(data)) <= 1


def chunks(data: Sequence[T], size: int) -> list[Sequence[T]]:
    """
    Split sequence into fixed-size groups.

    Args:
        data: Sequence to split
        size: Size of each chunk

    Example:
        >>> chunks([1, 2, 3, 4, 5, 6, 7, 8, 9], 3)
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

        Input grouped by 3 lines:

        >>> lines = ["name: Alice", "age: 30", "city: Paris",
        ...          "name: Bob", "age: 25", "city: London"]
        >>> for group in chunks(lines, 3):
        ...     print(group)
        ['name: Alice', 'age: 30', 'city: Paris']
        ['name: Bob', 'age: 25', 'city: London']
    """
    return [data[i : i + size] for i in range(0, len(data), size)]


def windows(data: Sequence[T], size: int) -> list[Sequence[T]]:
    """
    Sliding window over sequence.

    Args:
        data: Sequence to slide over
        size: Window size

    Example:
        >>> windows([1, 2, 3, 4, 5], 3)
        [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

        Sum of 3 consecutive values:

        >>> [sum(w) for w in windows([199, 200, 208, 210, 200], 3)]
        [607, 618, 618]
    """
    return [data[i : i + size] for i in range(len(data) - size + 1)]


def pairwise(data: Sequence[T]) -> list[tuple[T, T]]:
    """
    Return consecutive pairs.

    Example:
        >>> pairwise([1, 2, 3, 4])
        [(1, 2), (2, 3), (3, 4)]

        Count increases:

        >>> sum(1 for a, b in pairwise([199, 200, 208, 200, 207]) if b > a)
        3
    """
    return list(zip(data, data[1:]))


def rotate(data: Sequence[T], n: int) -> list[T]:
    """
    Rotate sequence by n positions.

    Args:
        data: Sequence to rotate
        n: Positions to rotate (positive = right, negative = left)

    Example:
        Rotate left:

        >>> rotate([1, 2, 3, 4, 5], -2)
        [3, 4, 5, 1, 2]

        Rotate right:

        >>> rotate([1, 2, 3, 4, 5], 2)
        [4, 5, 1, 2, 3]
    """
    if not data:
        return []
    n = n % len(data)
    return list(data[-n:]) + list(data[:-n])


def unique(data: Sequence[T]) -> list[T]:
    """
    Remove duplicates while preserving order.

    Example:
        >>> unique([1, 2, 2, 3, 1, 4, 2])
        [1, 2, 3, 4]

    Note: Unlike set(), this preserves the first occurrence order.
    """
    seen = set()
    result = []
    for item in data:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten(nested: Sequence[Sequence[T]]) -> list[T]:
    """
    Flatten one level of nesting.

    Example:
        >>> flatten([[1, 2], [3, 4], [5]])
        [1, 2, 3, 4, 5]
        >>> flatten([["a", "b"], ["c"], ["d", "e", "f"]])
        ['a', 'b', 'c', 'd', 'e', 'f']

    Note: Only flattens one level. For deeper nesting, apply multiple times.
    """
    return [item for sublist in nested for item in sublist]


__all__ = [
    "frequencies",
    "all_equal",
    "chunks",
    "windows",
    "pairwise",
    "rotate",
    "unique",
    "flatten",
]
