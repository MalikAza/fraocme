import statistics

from fraocme.ui import c


def print_header(text: str, width: int = 30) -> None:
    """Print a festive header with Christmas decorations."""
    border = "❄ " + "═" * (width - 4) + " ❄"
    print(f"\n{border}")
    print(f"  🎄 {text}")
    print(border)


def print_section(text: str, width: int = 30) -> None:
    """Print a section divider with winter theme."""
    stars = "⭐" * 3
    print(f"\n{stars} {text} {stars}")


def print_day_header(day: int) -> None:
    """Print a festive day header."""
    print_header("Day " + c.bold(c.green(str(day))))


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


def print_row_stats(row: list[int]) -> None:
    """
    Print a row with colored stats:
    - Green: maximum value
    - Red: minimum value
    - Yellow: median value
    - Muted: everything else
    """
    if not row:
        print("Empty row")
        return

    min_val = min(row)
    max_val = max(row)
    median_val = statistics.median(row)
    avg_val = statistics.mean(row)
    print(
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

    print("[" + ", ".join(colored) + "]")


def print_dict_row(data: dict[int, list[int]], key: int) -> None:
    """
    Print a single row from a dict by key with stats.

    Args:
        data: Dict from parse_adjacency_list
        key: The key to print

    Example:
        data = {190: [10, 19], 3267: [81, 40, 27]}
        print_dict_row(data, 190)
    """
    if key not in data:
        print(f"{c.red('Key not found')}: {key}")
        return

    values = data[key]
    min_val = min(values)
    max_val = max(values)
    median_val = statistics.median(values)
    avg_val = statistics.mean(values)

    # Stats line
    print(
        f"📊 Stats → {c.red('Min')}: {c.red(str(min_val))} │ "
        f"{c.green('Max')}: {c.green(str(max_val))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_val))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_val:.2f}')}"
    )

    # Colored values
    colored = [c.stat(val, min_val, max_val, median_val) for val in values]

    print(f"{c.cyan(str(key))} → [{', '.join(colored)}]")


def print_dict_head(data: dict[int, list[int]], n: int = 5) -> None:
    """
    Print first N rows from a dict with key stats.

    Args:
        data: Dict from parse_adjacency_list
        n: Number of rows to print (default: 5)

    Example:
        data = {190: [10, 19], 3267: [81, 40, 27], 83: [17, 5]}
        print_dict_head(data, 2)
    """
    if not data:
        print("Empty dict")
        return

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

    print(
        f"🔑 Keys ({c.cyan(str(len(all_keys)))}) → "
        f"{c.red('Min')}: {c.red(str(min_key))} │ "
        f"{c.green('Max')}: {c.green(str(max_key))} │ "
        f"{c.yellow('Med')}: {c.yellow(str(median_key))} │ "
        f"{c.cyan('Avg')}: {c.cyan(f'{avg_key:.2f}')}"
    )
    print(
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

        print(f"{key_str} → [{', '.join(colored)}]")

    remaining = len(all_keys) - n
    if remaining > 0:
        print(c.muted(f"... and {remaining} more"))


def print_max_in_rows(grid: list[list[int]]) -> None:
    """Print the maximum value in each row."""
    for row in grid:
        if row:
            max_val = max(row)
            print(max_val)
        else:
            print("Empty row")
