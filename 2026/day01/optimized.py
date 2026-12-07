from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

from aoc import Solution

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

# Replace this if Part 2 gives a different example.
EXAMPLE_2 = EXAMPLE


class Day(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return [int(x) for x in text.split()]

    # Time O(n + u), space O(u), where n = number of ids and u = number of distinct ids.
    # Concepts: hash map counting (Counter), then partial selection with a heap
    # (nlargest) so only the top 3 are found, not a full sort of all u ids.
    def part1(self) -> int:
        counts = Counter(self.data)
        top_three = nlargest(3, counts, key=counts.__getitem__)
        return prod(top_three)

    # Time O(n + u), space O(u).
    # Concepts: hash map counting (Counter), then partial selection with a heap
    # (nsmallest) for the 3 lowest counts.
    def part2(self) -> int:
        counts = Counter(self.data)
        bottom_three = nsmallest(3, counts, key=counts.__getitem__)
        return prod(bottom_three)


def test_part1():
    assert Day(EXAMPLE).part1() == 186276


def test_part2():
    assert Day(EXAMPLE_2).part2() == 193050


if __name__ == "__main__":
    Day.main()
