r"""
Colors and `format_*` helpers for readable debug output.

## When to use

Inside `Solver.debug(...)`. Every `format_*` function returns a string (never
prints), so it composes with f-strings and `self.debug(lambda: ...)`.

## Typical AoC example

>>> from fraocme.ui import c, format_row_stats
>>> c.red("Error!") == "\033[31mError!\033[0m"
True
>>> "Max" in format_row_stats([3, 1, 4, 1, 5])
True

Inside a solver (output shown without ANSI codes):

```python
self.debug(c.cyan("Parsed"), len(data), "rows")
self.debug(lambda: format_row_stats(numbers))   # Stats -> Min: 1 | Max: 5 ...
```

## What is available

- `c`: color and style helpers (`c.red`, `c.bold`, `c.underline`, `c.muted`,
  semantic `c.success` / `c.error` / `c.warning` / `c.info`); `Colors` holds
  the raw ANSI codes.
- `format_header`, `format_section`: titled blocks.
- `format_row_stats`, `format_max_in_rows`: numeric rows.
- `format_dict_row`, `format_dict_head`: dictionaries.

Grid, graph, cycle and range displays live in their own domains.
"""

from ._colors import Colors, c
from ._printer import (
    format_dict_head,
    format_dict_row,
    format_header,
    format_max_in_rows,
    format_row_stats,
    format_section,
)

__all__ = [
    "Colors",
    "c",
    "format_header",
    "format_section",
    "format_row_stats",
    "format_dict_row",
    "format_dict_head",
    "format_max_in_rows",
]
