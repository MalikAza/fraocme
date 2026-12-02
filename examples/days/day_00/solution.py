import time

from fraocme import Solver
from fraocme.parse import char_lines
from fraocme.profiling import benchmark, timed
from fraocme.ranges import format_ranges
from fraocme.ui import c, format_dict_head, format_dict_row, format_row_stats


class Day0(Solver):
    @timed  # ex timed decorator test
    def parse(self, raw: str) -> list[list[int]]:
        return char_lines(raw)

    def part1(self, data: list[list[int]]) -> int:
        # Example debug output
        self.debug(c.muted("Loaded rows:"), len(data))
        self.debug(lambda: format_row_stats(data[0]))

        # Example: format_ranges
        example_ranges = [(1, 5), (10, 25), (30, 35), (50, 100), (120, 150)]
        self.debug(lambda: format_ranges(example_ranges, head=3, tail=1))

        # Example: format_dict_row
        example_dict = {
            190: [10, 19],
            3267: [81, 40, 27],
            83: [17, 5],
            156: [15, 6, 20],
        }
        self.debug(lambda: format_dict_row(example_dict, 3267))

        # Example: format_dict_head
        self.debug(lambda: format_dict_head(example_dict, n=3))

        time.sleep(0.1)
        return sum(max(line) for line in data)

    @benchmark(iterations=10)  # ex benchmark decorator test
    def part2(self, data: list[list[int]]) -> int:
        time.sleep(0.05)
        return sum(sum(line) for line in data)
