"""
Integer ranges: overlap, merge, subtract, coverage.

## When to use

"Fresh ingredient IDs", "seed ranges", "how many positions are covered":
anything described by `(start, end)` intervals. By default ranges are
inclusive on both ends; `RangeMode` switches to half-open or exclusive.

## Typical AoC example

>>> from fraocme.ranges import merge_ranges, range_coverage, within_range
>>> spans = [(1, 5), (3, 8), (10, 12)]
>>> merge_ranges(spans)
[(1, 8), (10, 12)]
>>> range_coverage(spans)
9
>>> within_range(7, spans)
True

## Display

`format_ranges` returns a colored summary string for `Solver.debug`.
"""

import statistics
from enum import Enum

from fraocme.ui._colors import c


class RangeMode(Enum):
    """Counting mode for range operations."""

    INCLUSIVE = "inclusive"  # Both endpoints: [start, end]
    HALF_OPEN = "half-open"  # Exclude end: [start, end)
    EXCLUSIVE = "exclusive"  # Exclude both: (start, end)


def ranges_overlap(r1: tuple[int, int], r2: tuple[int, int]) -> bool:
    """
    Check if two ranges overlap.

    Args:
        r1: First range as (start, end)
        r2: Second range as (start, end)

    Example:
        Overlapping (they share 3, 4, 5):

        >>> ranges_overlap((1, 5), (3, 8))
        True

        Not overlapping (no shared values):

        >>> ranges_overlap((1, 5), (6, 10))
        False

        Touching (they share 5):

        >>> ranges_overlap((1, 5), (5, 10))
        True
    """
    return r1[0] <= r2[1] and r2[0] <= r1[1]


def range_intersection(
    r1: tuple[int, int], r2: tuple[int, int]
) -> tuple[int, int] | None:
    """
    Get the overlapping part of two ranges.

    Args:
        r1: First range as (start, end)
        r2: Second range as (start, end)

    Returns:
        Overlapping range or None if no overlap

    Example:
        >>> range_intersection((1, 10), (5, 15))
        (5, 10)

        No overlap gives None:

        >>> range_intersection((1, 5), (7, 10)) is None
        True

        One range contains the other:

        >>> range_intersection((1, 20), (5, 10))
        (5, 10)
    """
    start = max(r1[0], r2[0])
    end = min(r1[1], r2[1])
    if start <= end:
        return (start, end)
    return None


def merge_ranges(
    ranges: list[tuple[int, int]], inclusive: bool = True
) -> list[tuple[int, int]]:
    """
    Merge overlapping/adjacent ranges into non-overlapping ones.

    Example:
        The first two ranges are merged:

        >>> merge_ranges([(1, 5), (3, 8), (10, 15)])
        [(1, 8), (10, 15)]

        Adjacent ranges (5 and 6) are merged when ``inclusive=True``:

        >>> merge_ranges([(1, 5), (6, 10), (20, 25)])
        [(1, 10), (20, 25)]

        With ``inclusive=False`` adjacent ranges stay separate:

        >>> merge_ranges([(1, 5), (6, 10), (20, 25)], inclusive=False)
        [(1, 5), (6, 10), (20, 25)]

        Unsorted input is sorted first:

        >>> merge_ranges([(10, 15), (1, 5), (3, 8)])
        [(1, 8), (10, 15)]
    """
    if not ranges:
        return []
    sorted_ranges = sorted(ranges)
    merged = [sorted_ranges[0]]
    for start, end in sorted_ranges[1:]:
        if start <= merged[-1][1] + (1 if inclusive else 0):
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def within_range(
    value: int, ranges: list[tuple[int, int]], inclusive: bool = True
) -> bool:
    """
    Check if one int is in any of the given ranges.

    Args:
        ranges: List of ranges as (start, end)

    Returns:
        Boolean indicating if the int is in any range

    Example:
        >>> within_range(1, [(1, 5), (3, 7), (10, 15), (14, 20)])
        True

        Exclusive (endpoints do not count):

        >>> within_range(5, [(1, 5), (6, 10)], inclusive=False)
        False

        Value falling between ranges:

        >>> within_range(7, [(1, 3), (4, 6), (8, 10)])
        False
    """
    for start, end in ranges:
        if inclusive:
            if start <= value <= end:
                return True
        else:
            if start < value < end:
                return True
    return False


def subtract_interval(
    base: tuple[int, int], remove: tuple[int, int]
) -> list[tuple[int, int]]:
    """
    Subtract one interval from another, returning remaining pieces.

    Args:
        base: The base interval as (start, end)
        remove: The interval to remove from base as (start, end)

    Returns:
        List of remaining intervals (0, 1 or 2 tuples). Endpoints are inclusive.

    Example:
        >>> subtract_interval((1, 10), (3, 5))
        [(1, 2), (6, 10)]
        >>> subtract_interval((1, 5), (5, 10))
        [(1, 4)]

        No overlap leaves the base unchanged:

        >>> subtract_interval((1, 5), (6, 10))
        [(1, 5)]
    """
    a, b = base
    c, d = remove

    # No overlap
    if d < a or c > b:
        return [base]

    # Remove covers base entirely
    if c <= a and d >= b:
        return []

    remaining: list[tuple[int, int]] = []

    # Left piece
    if c > a:
        left_end = min(b, c - 1)
        if a <= left_end:
            remaining.append((a, left_end))

    # Right piece
    if d < b:
        right_start = max(a, d + 1)
        if right_start <= b:
            remaining.append((right_start, b))

    return remaining


def range_coverage(
    ranges: list[tuple[int, int]], mode: RangeMode = RangeMode.HALF_OPEN
) -> int:
    """
    Calculate total coverage of ranges.

    Args:
        ranges: List of ranges as (start, end)
        mode: Counting mode (default: RangeMode.HALF_OPEN)
            - RangeMode.INCLUSIVE: Both endpoints [start, end]
            - RangeMode.HALF_OPEN: Exclude end [start, end)
            - RangeMode.EXCLUSIVE: Exclude both (start, end)

    Returns:
        Total coverage as int

    Example:
        For range (10, 15):

        - INCLUSIVE: 6 values (10, 11, 12, 13, 14, 15)
        - HALF_OPEN: 5 values (10, 11, 12, 13, 14)
        - EXCLUSIVE: 4 values (11, 12, 13, 14)

        >>> from fraocme.ranges import RangeMode
        >>> ranges = [(3, 5), (10, 14), (16, 20), (12, 18)]
        >>> range_coverage(ranges, mode=RangeMode.INCLUSIVE)
        14
        >>> range_coverage(ranges, mode=RangeMode.HALF_OPEN)
        12
        >>> range_coverage(ranges, mode=RangeMode.EXCLUSIVE)
        10
    """
    # Convert mode to inclusive boolean for merge_ranges
    merge_inclusive = mode != RangeMode.EXCLUSIVE
    merged = merge_ranges(ranges, inclusive=merge_inclusive)
    total = 0
    for start, end in merged:
        if mode == RangeMode.INCLUSIVE:
            total += end - start + 1  # [start, end]
        elif mode == RangeMode.EXCLUSIVE:
            total += end - start - 1  # (start, end)
        else:  # HALF_OPEN
            total += end - start  # [start, end)
    return total


def format_ranges(
    ranges: list[tuple[int, int]],
    mode: RangeMode = RangeMode.HALF_OPEN,
    head: int | None = 5,
    width: int = 50,
    tail: int | None = None,
) -> str:
    """
    Format ranges on a number line with stats.

    Args:
        ranges: List of (start, end) tuples
        mode: Counting mode (default: RangeMode.HALF_OPEN)
            - RangeMode.INCLUSIVE: Both endpoints [start, end]
            - RangeMode.HALF_OPEN: Exclude end [start, end)
            - RangeMode.EXCLUSIVE: Exclude both (start, end)
        width: Character width for the visualization
        head: Show first N ranges (default: 5, None for all)
        tail: Show last N ranges (default: None)

    Example:
        For range (10, 15):

        - INCLUSIVE: 6 values (10, 11, 12, 13, 14, 15)
        - HALF_OPEN: 5 values (10, 11, 12, 13, 14)
        - EXCLUSIVE: 4 values (11, 12, 13, 14)

        The output is colored with ANSI codes (shown here without them):

        >>> from fraocme.ranges import RangeMode
        >>> ranges = [(1, 5), (10, 15), (20, 25)]
        >>> print(format_ranges(ranges, mode=RangeMode.INCLUSIVE))  # doctest: +SKIP
        📏 Ranges: 3 total │ Span: 1 → 25 │ Coverage: 17
        📊 Length → Min: 5 │ Max: 6 │ Med: 6 │ Avg: 5.67
          1-5 (5)  [████████··········································]
        10-15 (6)  [··················███████████·····················]
        20-25 (6)  [·······································███████████]
    """
    if not ranges:
        return "No ranges"

    total = len(ranges)
    all_starts = [r[0] for r in ranges]
    all_ends = [r[1] for r in ranges]

    # Calculate lengths based on mode
    if mode == RangeMode.INCLUSIVE:
        lengths = [end - start + 1 for start, end in ranges]  # [start, end]
    elif mode == RangeMode.EXCLUSIVE:
        lengths = [end - start - 1 for start, end in ranges]  # (start, end)
    else:  # HALF_OPEN
        lengths = [end - start for start, end in ranges]  # [start, end)

    global_min = min(all_starts)
    global_max = max(all_ends)
    span = global_max - global_min or 1

    # Stats
    min_len = min(lengths)
    max_len = max(lengths)
    avg_len = statistics.mean(lengths)
    median_len = statistics.median(lengths)
    total_coverage = sum(lengths)

    out: list[str] = []

    # Summary header
    out.append(
        f"📏 Ranges: {c.cyan(str(total))} total │ "
        f"Span: {c.green(str(global_min))} → {c.green(str(global_max))} │ "
        f"Coverage: {c.magenta(str(total_coverage))}"
    )
    out.append(
        f"📊 Length → {c.red('Min')}: {c.red(str(min_len))} │ "
        f"{c.green('Max')}: {c.green(str(max_len))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_len))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_len:.2f}')}"
    )

    # Calculate max label width for alignment
    max_label_len = max(len(f"{s}-{e}") for s, e in ranges)
    max_len_digits = len(str(max_len))

    def format_range(start: int, end: int) -> str:
        if mode == RangeMode.INCLUSIVE:
            length = end - start + 1  # [start, end]
        elif mode == RangeMode.EXCLUSIVE:
            length = end - start - 1  # (start, end)
        else:  # HALF_OPEN
            length = end - start  # [start, end)
        label = f"{start}-{end}".rjust(max_label_len)
        length_padded = str(length).rjust(max_len_digits)
        len_str = c.stat(length, min_len, max_len, median_len)
        # Replace the number in len_str with padded version
        len_display = len_str.replace(str(length), length_padded)
        start_pos = int((start - global_min) / span * width)
        end_pos = int((end - global_min) / span * width)
        bar_len = max(1, end_pos - start_pos)
        line = (
            c.muted("·") * start_pos
            + c.green("█") * bar_len
            + c.muted("·") * (width - start_pos - bar_len)
        )
        return f"{c.cyan(label)} ({len_display})  [{line}]"

    # Calculate ellipsis padding
    ellipsis_pad = max_label_len + max_len_digits + 6

    # Determine which ranges to show
    if head is None and tail is None:
        for start, end in ranges:
            out.append(format_range(start, end))
    else:
        head_n = head or 0
        tail_n = tail or 0

        for start, end in ranges[:head_n]:
            out.append(format_range(start, end))

        hidden = total - head_n - tail_n
        if hidden > 0:
            out.append(" " * ellipsis_pad + c.muted(f"... {hidden} more ..."))

        if tail_n > 0:
            for start, end in ranges[-tail_n:]:
                out.append(format_range(start, end))

    return "\n".join(out)


__all__ = [
    "RangeMode",
    "ranges_overlap",
    "range_intersection",
    "merge_ranges",
    "within_range",
    "subtract_interval",
    "range_coverage",
    "format_ranges",
]
