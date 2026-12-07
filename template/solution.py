from aoc import Solution

EXAMPLE = """\
"""

# Replace this if Part 2 gives a different example.
EXAMPLE_2 = EXAMPLE


class Day(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        return text.strip().splitlines()

    def part1(self) -> int:
        return 0

    def part2(self) -> int:
        return 0


def test_part1():
    assert Day(EXAMPLE).part1() == 0


def test_part2():
    assert Day(EXAMPLE_2).part2() == 0


if __name__ == "__main__":
    Day.main()
