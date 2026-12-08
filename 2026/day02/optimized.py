from collections import Counter

from aoc import Solution

EXAMPLE = """\
obbvb
"""

EXAMPLE_2_1 = """\
vrvbvg
"""

EXAMPLE_2_2 = """\
groovyyoyo
"""

EXAMPLE_2_3 = """\
roygbvroygbvroygbv
"""

# The waypoint colors in the order the robot visits them. The sequence wraps around.
CYCLE = "roygbv"


def distance(start: str, target: str) -> int:
    """Steps around CYCLE from start to target. The same color is a full lap of 6."""
    steps = (CYCLE.index(target) - CYCLE.index(start)) % len(CYCLE)
    return steps or len(CYCLE)


class Day(Solution[str]):
    def parse(self, text: str) -> str:
        return text.strip()

    # Time O(n), space O(1): one pass over the instructions, each costing O(1) for a 6-color cycle.
    def part1(self) -> int:
        position = "r"
        total = 0
        for color in self.data:
            total += distance(position, color)
            position = color
        return total

    # Time O(n), space O(1): count each color once (hash map counting), then take the furthest
    # remaining color as one block. At most 6 blocks, because each color is used up in its block.
    def part2(self) -> int:
        remaining = Counter(self.data)
        position = "r"
        total = 0
        while remaining:
            color = max(remaining, key=lambda c: distance(position, c))
            count = remaining.pop(color)
            # The first instruction moves from position. Each repeat of the same color is a full lap.
            total += distance(position, color) + len(CYCLE) * (count - 1)
            position = color
        return total


def test_part1():
    assert Day(EXAMPLE).part1() == 16


def test_part2():
    assert Day(EXAMPLE_2_1).part2() == 33
    assert Day(EXAMPLE_2_2).part2() == 55
    assert Day(EXAMPLE_2_3).part2() == 103


if __name__ == "__main__":
    Day.main()
