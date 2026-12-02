import re
import unittest
from contextlib import redirect_stdout
from io import StringIO

from fraocme import memoize_recursive, parse
from fraocme.grid import (
    Grid,
    format_grid,
    format_grid_diff,
    format_grid_heatmap,
    format_grid_neighbors,
    format_grid_path,
)
from fraocme.ranges import format_ranges
from fraocme.sequences import (
    all_equal,
    chunks,
    flatten,
    frequencies,
    pairwise,
    rotate,
    unique,
    windows,
)
from fraocme.ui import (
    format_dict_head,
    format_dict_row,
    format_header,
    format_max_in_rows,
    format_row_stats,
    format_section,
)

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def strip_ansi(text: str) -> str:
    return ANSI_RE.sub("", text)


class TestFormatReturnsStr(unittest.TestCase):
    """Every format_* returns a str and writes nothing to stdout."""

    def test_format_functions_return_str_without_printing(self):
        grid = Grid.from_digits("123\n456")
        calls = [
            lambda: format_grid(grid),
            lambda: format_grid_heatmap(grid),
            lambda: format_grid_path(grid, [(0, 0), (1, 0), (2, 0)]),
            lambda: format_grid_diff(grid, grid),
            lambda: format_grid_neighbors(grid, (1, 1)),
            lambda: format_ranges([(1, 3), (5, 6)]),
            lambda: format_row_stats([1, 2, 4, 4]),
            lambda: format_dict_row({1: [1, 2]}, 1),
            lambda: format_dict_head({1: [1, 2]}),
            lambda: format_max_in_rows([[1, 2]]),
            lambda: format_header("x"),
            lambda: format_section("x"),
        ]
        for call in calls:
            buf = StringIO()
            with redirect_stdout(buf):
                result = call()
            self.assertIsInstance(result, str)
            self.assertEqual(buf.getvalue(), "")


class TestCommonPrinter(unittest.TestCase):
    """Test common printer functions."""

    def test_format_max_in_rows_basic(self):
        """Test format_max_in_rows prints max of each row."""
        grid = [[1, 5, 3], [2, 4, 6], [7, 2, 1]]

        result = format_max_in_rows(grid)

        output = result.strip().split("\n")
        self.assertEqual(output, ["5", "6", "7"])

    def test_format_max_in_rows_single_row(self):
        """Test format_max_in_rows with single row."""
        grid = [[1, 5, 3]]

        result = format_max_in_rows(grid)

        output = result.strip()
        self.assertEqual(output, "5")

    def test_format_max_in_rows_single_element(self):
        """Test format_max_in_rows with single element per row."""
        grid = [[1], [5], [3]]

        result = format_max_in_rows(grid)

        output = result.strip().split("\n")
        self.assertEqual(output, ["1", "5", "3"])

    def test_format_max_in_rows_empty_row(self):
        """Test format_max_in_rows handles empty row."""
        grid = [[1, 2], [], [3, 4]]

        result = format_max_in_rows(grid)

        output = result.strip().split("\n")
        self.assertEqual(output[0], "2")
        self.assertEqual(output[1], "Empty row")
        self.assertEqual(output[2], "4")

    def test_format_max_in_rows_negative_numbers(self):
        """Test format_max_in_rows with negative numbers."""
        grid = [[-1, -5, -3], [-2, -4, -6]]

        result = format_max_in_rows(grid)

        output = result.strip().split("\n")
        self.assertEqual(output, ["-1", "-2"])

    def test_format_max_in_rows_mixed_numbers(self):
        """Test format_max_in_rows with mixed positive/negative numbers."""
        grid = [[1, -5, 3], [-2, 4, -6]]

        result = format_max_in_rows(grid)

        output = result.strip().split("\n")
        self.assertEqual(output, ["3", "4"])


class TestCommonParser(unittest.TestCase):
    def test_sections(self):
        raw = "a\nb\n\nc\n"
        self.assertEqual(parse.sections(raw), ["a\nb", "c"])

    def test_lines_and_ints(self):
        raw = "1\n2\n-3"
        self.assertEqual(parse.lines(raw), ["1", "2", "-3"])
        self.assertEqual(parse.ints(raw), [1, 2, -3])

    def test_ranges(self):
        raw = "1-5,10-12,20-20"
        self.assertEqual(parse.ranges(raw), [(1, 5), (10, 12), (20, 20)])

    def test_mapped(self):
        raw = "1,2\n3,4"
        result = parse.mapped(raw, lambda line: tuple(map(int, line.split(","))))
        self.assertEqual(result, [(1, 2), (3, 4)])

    def test_coordinates(self):
        raw = "10,20\n30,40\n50,60"
        self.assertEqual(parse.coordinates(raw), [(10, 20), (30, 40), (50, 60)])

    def test_coordinates_3d(self):
        raw = "1,2,3\n4,5,6\n7,8,9"
        self.assertEqual(parse.coordinates(raw), [(1, 2, 3), (4, 5, 6), (7, 8, 9)])

    def test_coordinates_with_delimiter(self):
        raw = "10 20\n30 40"
        self.assertEqual(parse.coordinates(raw, delimiter=" "), [(10, 20), (30, 40)])

    def test_coordinates_with_float(self):
        raw = "1.5,2.5\n3.5,4.5"
        self.assertEqual(
            parse.coordinates(raw, value_type=float), [(1.5, 2.5), (3.5, 4.5)]
        )

    def test_coordinates_inline_space_separated(self):
        """Test inline coordinates separated by spaces: '1,2 3,4 5,6'"""
        raw = "1,2 3,4 5,6"
        self.assertEqual(
            parse.coordinates(raw, coord_delimiter=" "), [(1, 2), (3, 4), (5, 6)]
        )

    def test_coordinates_inline_dash_notation(self):
        """Test inline coordinates with dash notation: '1-2 3-4 5-6'"""
        raw = "1-2 3-4 5-6"
        self.assertEqual(
            parse.coordinates(raw, delimiter="-", coord_delimiter=" "),
            [(1, 2), (3, 4), (5, 6)],
        )

    def test_coordinates_inline_comma_separated(self):
        """Test inline coordinates separated by commas: '1-2,3-4,5-6'"""
        raw = "1-2,3-4,5-6"
        self.assertEqual(
            parse.coordinates(raw, delimiter="-", coord_delimiter=","),
            [(1, 2), (3, 4), (5, 6)],
        )

    def test_coordinates_named_with_mapped(self):
        """Test parsing named coordinates like 'x=1, y=2, z=3' using mapped."""
        import re

        raw = "x=10, y=20, z=30\nx=40, y=50, z=60"
        result = parse.mapped(
            raw,
            lambda line: tuple(int(x) for x in re.findall(r"-?\d+", line)),
        )
        self.assertEqual(result, [(10, 20, 30), (40, 50, 60)])


class TestCommonUtils(unittest.TestCase):
    def test_frequencies_and_all_equal(self):
        data = ["a", "b", "a", "c", "a", "b"]
        self.assertEqual(frequencies(data), {"a": 3, "b": 2, "c": 1})
        self.assertTrue(all_equal([7, 7, 7]))
        self.assertFalse(all_equal([1, 2, 1]))
        self.assertTrue(all_equal([]))

    def test_chunks_windows_pairwise(self):
        data = [1, 2, 3, 4, 5, 6, 7]
        self.assertEqual(chunks(data, 3), [[1, 2, 3], [4, 5, 6], [7]])
        self.assertEqual(windows([1, 2, 3, 4], 2), [[1, 2], [2, 3], [3, 4]])
        self.assertEqual(pairwise([1, 2, 3, 4]), [(1, 2), (2, 3), (3, 4)])

    def test_rotate_unique_flatten(self):
        self.assertEqual(rotate([1, 2, 3, 4, 5], -2), [3, 4, 5, 1, 2])
        self.assertEqual(rotate([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3])
        self.assertEqual(rotate([], 3), [])
        self.assertEqual(unique([1, 2, 2, 3, 1, 4, 2]), [1, 2, 3, 4])
        self.assertEqual(flatten([[1, 2], [3, 4], [5]]), [1, 2, 3, 4, 5])

    def test_memoize_recursive_cache_and_clear(self):
        @memoize_recursive
        def double(n):
            return n * 2

        # computed and cached
        self.assertEqual(double(4), 8)
        self.assertIn((4,), double.cache)

        # clear cache
        double.clear_cache()
        self.assertEqual(double.cache, {})

    def test_memoize_recursive_recursive_behavior(self):
        calls = {"count": 0}

        @memoize_recursive
        def fib(n):
            calls["count"] += 1
            if n < 2:
                return n
            return fib(n - 1) + fib(n - 2)

        calls["count"] = 0
        self.assertEqual(fib(6), 8)
        first_calls = calls["count"]

        # calling again should use cache and not increase underlying calls
        self.assertEqual(fib(6), 8)
        self.assertEqual(calls["count"], first_calls)


class TestCommonPrinterExtras(unittest.TestCase):
    def test_format_row_stats_empty_and_basic(self):
        buf = format_row_stats([])
        self.assertIn("Empty row", buf)

        buf = format_row_stats([1, 2, 4, 4])
        output = strip_ansi(buf)
        self.assertIn("Min", output)
        self.assertIn("Max", output)
        self.assertIn("Med", output)
        self.assertIn("Avg", output)
        self.assertIn("[", output)

    def test_format_ranges_empty_and_basic(self):
        buf = format_ranges([])
        self.assertIn("No ranges", buf)

        buf = format_ranges([(1, 3), (5, 6)], width=10, head=None)
        output = strip_ansi(buf)
        self.assertIn("Ranges", output)
        self.assertIn("1-3", output)
        self.assertIn("5-6", output)

    def test_format_dict_row(self):
        data = {190: [10, 19], 83: [17, 5]}

        buf = format_dict_row(data, 999)
        self.assertIn("Key not found", buf)

        buf = format_dict_row(data, 190)
        output = strip_ansi(buf)
        self.assertIn("190", output)
        self.assertIn("10", output)
        self.assertIn("19", output)

    def test_format_dict_head(self):
        empty_buf = format_dict_head({})
        self.assertIn("Empty dict", empty_buf)

        data = {190: [10, 19], 83: [17, 5], 3267: [81, 40, 27]}
        buf = format_dict_head(data, n=2)
        output = strip_ansi(buf)
        self.assertIn("Keys", output)
        self.assertIn("Values", output)
        self.assertIn("... and 1 more", output)


class TestPublicAll(unittest.TestCase):
    """Every name in a public module's __all__ must exist."""

    def test_all_names_exist(self):
        import importlib
        import pkgutil

        import fraocme

        checked = []
        for info in pkgutil.iter_modules(fraocme.__path__, "fraocme."):
            leaf = info.name.rsplit(".", 1)[1]
            if leaf.startswith("_") or leaf in ("examples", "cli", "test_runner"):
                continue
            checked.append(info.name)
            with self.subTest(module=info.name):
                mod = importlib.import_module(info.name)
                for name in getattr(mod, "__all__", []):
                    self.assertTrue(hasattr(mod, name), f"{info.name}.{name}")
        for flat in ("parse", "ranges", "sequences", "geometry"):
            self.assertIn(f"fraocme.{flat}", checked)

    def test_parse_star_import(self):
        ns: dict = {}
        exec("from fraocme.parse import *", ns)
        self.assertIn("ints", ns)


if __name__ == "__main__":
    unittest.main()
