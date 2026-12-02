import statistics

from ._colors import c


def format_header(text: str, width: int = 30) -> str:
    """Format a festive header with Christmas decorations."""
    border = "❄ " + "═" * (width - 4) + " ❄"
    return f"\n{border}\n  🎄 {text}\n{border}"


def format_section(text: str, width: int = 30) -> str:
    """Format a section divider with winter theme."""
    stars = "⭐" * 3
    return f"\n{stars} {text} {stars}"


def print_day_header(day: int) -> None:
    """Print a festive day header."""
    print(format_header("Day " + c.bold(c.green(str(day)))))


def print_part_result(part: int, answer: int, elapsed_ms: float) -> None:
    """Print a successful part result with formatting."""
    part_name = "one" if part == 1 else "two"
    star = "⭐" if part == 1 else "🌟"
    formatted_answer = c.success(str(answer))
    formatted_time = c.muted(f"({c.time(elapsed_ms)})")
    print(f"  {star} Part {c.cyan(part_name)}: {formatted_answer} {formatted_time}")


def print_part_error(part: int, error: Exception) -> None:
    """Print a part error with formatting."""
    part_name = "one" if part == 1 else "two"
    print(f"  ❌ Part {c.cyan(part_name)}: {c.error(f'ERROR - {error}')}")


def print_timed(func_name: str, elapsed_ms: float) -> None:
    """Print a compact, single-line timed badge.

    Format example:
        [TIMED] parse ........ 0.01ms
    """
    label_plain = "- [TIMED]"
    time_plain = f"{elapsed_ms:.3f}ms"

    name_inner = c.cyan(func_name)
    time_inner = c.info(f"{elapsed_ms:.3f}ms")

    total_width = 48
    used = len(label_plain) + 1 + len(func_name) + 1 + len(time_plain)
    dots_count = max(1, total_width - used)
    dots_plain = "." * dots_count

    line = f"{label_plain} {name_inner} {dots_plain} {time_inner}"

    print(c.muted(line))


def print_benchmark(
    func_name: str, iterations: int, avg: float, min_t: float, max_t: float
) -> None:
    """Print benchmark stats in a compact, readable format.

    Keeps plain tokens like 'avg', 'min', 'max', and '<n> runs' so tests
    that search for those substrings continue to pass.
    """
    label = c.muted("- [") + c.muted("BENCH") + c.muted("]")

    avg_inner = c.info(f"{avg:.2f}ms")
    min_inner = c.green(f"{min_t:.2f}ms")
    max_inner = c.red(f"{max_t:.2f}ms")

    line = (
        f"{label} {c.cyan(func_name)} ({iterations} runs) "
        f"avg={avg_inner} min={min_inner} max={max_inner}"
    )

    print(c.muted(line))


def format_row_stats(row: list[int]) -> str:
    """
    Format a row with colored stats:
    - Green: maximum value
    - Red: minimum value
    - Yellow: median value
    - Muted: everything else
    """
    out: list[str] = []
    if not row:
        return "Empty row"

    min_val = min(row)
    max_val = max(row)
    median_val = statistics.median(row)
    avg_val = statistics.mean(row)
    out.append(
        f"📊 Stats → {c.red('Min')}: {c.red(str(min_val))} │ "
        f"{c.green('Max')}: {c.green(str(max_val))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_val))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_val:.2f}')}"
    )

    colored = []
    for val in row:
        colored_val = c.stat(val, min_val, max_val, median_val)
        if val == avg_val:
            colored_val = c.underline(colored_val)
        colored.append(colored_val)

    out.append("[" + ", ".join(colored) + "]")
    return "\n".join(out)


def format_dict_row(data: dict[int, list[int]], key: int) -> str:
    """
    Format a single row from a dict by key with stats.

    Args:
        data: Dict from parse_adjacency_list
        key: The key to format

    Example:
        The output is colored with ANSI codes (shown here without them).

        >>> from fraocme.ui import format_dict_row
        >>> data = {190: [10, 19], 3267: [81, 40, 27]}
        >>> print(format_dict_row(data, 190))  # doctest: +SKIP
        📊 Stats → Min: 10 │ Max: 19 │ Med: 14.5 │ Avg: 14.50
        190 → [10, 19]
    """
    out: list[str] = []
    if key not in data:
        return f"{c.red('Key not found')}: {key}"

    values = data[key]
    min_val = min(values)
    max_val = max(values)
    median_val = statistics.median(values)
    avg_val = statistics.mean(values)

    # Stats line
    out.append(
        f"📊 Stats → {c.red('Min')}: {c.red(str(min_val))} │ "
        f"{c.green('Max')}: {c.green(str(max_val))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_val))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_val:.2f}')}"
    )

    # Colored values
    colored = [c.stat(val, min_val, max_val, median_val) for val in values]

    out.append(f"{c.cyan(str(key))} → [{', '.join(colored)}]")
    return "\n".join(out)


def format_dict_head(data: dict[int, list[int]], n: int = 5) -> str:
    """
    Format first N rows from a dict with key stats.

    Args:
        data: Dict from parse_adjacency_list
        n: Number of rows to format (default: 5)

    Example:
        The output is colored with ANSI codes (shown here without them).

        >>> from fraocme.ui import format_dict_head
        >>> data = {190: [10, 19], 3267: [81, 40, 27], 83: [17, 5]}
        >>> print(format_dict_head(data, 2))  # doctest: +SKIP
        🔑 Keys (3) → Min: 83 │ Max: 3267 │ Med: 190 │ Avg: 1180.00
        📊 Values → Min: 5 │ Max: 81 │ Med: 19 │ Avg: 28.43
          190 → [10, 19]
         3267 → [81, 40, 27]
        ... and 1 more
    """
    out: list[str] = []
    if not data:
        return "Empty dict"

    keys = list(data.keys())
    all_keys = keys
    keys = keys[:n]

    # Key stats
    min_key = min(all_keys)
    max_key = max(all_keys)
    median_key = statistics.median(all_keys)
    avg_key = statistics.mean(all_keys)

    # Value stats (flatten all values)
    all_values = [v for vals in data.values() for v in vals]
    min_val = min(all_values)
    max_val = max(all_values)
    median_val = statistics.median(all_values)
    avg_val = statistics.mean(all_values)

    out.append(
        f"🔑 Keys ({c.cyan(str(len(all_keys)))}) → "
        f"{c.red('Min')}: {c.red(str(min_key))} │ "
        f"{c.green('Max')}: {c.green(str(max_key))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_key))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_key:.2f}')}"
    )
    out.append(
        f"📊 Values → "
        f"{c.red('Min')}: {c.red(str(min_val))} │ "
        f"{c.green('Max')}: {c.green(str(max_val))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_val))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_val:.2f}')}"
    )

    max_key_len = max(len(str(k)) for k in keys)

    for key in keys:
        values = data[key]
        # Color key based on all keys (+10 for ANSI codes)
        key_str = c.stat(key, min_key, max_key, median_key).rjust(max_key_len + 10)

        # Color values based on all values
        colored = [c.stat(val, min_val, max_val, median_val) for val in values]

        out.append(f"{key_str} → [{', '.join(colored)}]")

    remaining = len(all_keys) - n
    if remaining > 0:
        out.append(c.muted(f"... and {remaining} more"))
    return "\n".join(out)


def format_max_in_rows(grid: list[list[int]]) -> str:
    """Format the maximum value in each row (one per line)."""
    out: list[str] = []
    for row in grid:
        if row:
            max_val = max(row)
            out.append(str(max_val))
        else:
            out.append("Empty row")
    return "\n".join(out)
