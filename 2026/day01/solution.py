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


class Day(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        return text.strip().splitlines()

    def part1(self) -> int:
        # Get the count of every id in the list
        id_counts = {}
        for id in self.data:
            id_counts[id] = id_counts.get(id, 0) + 1

        # Get the ids of the top three maximum counts
        top_three_max_ids = sorted(id_counts, key=lambda k: id_counts[k], reverse=True)[:3]

        # Return the product of the 3 most frequently occurring ids
        return int(top_three_max_ids[0]) * int(top_three_max_ids[1]) * int(top_three_max_ids[2])

    def part2(self) -> int:
        # Get the count of every id in the list
        id_counts = {}
        for id in self.data:
            id_counts[id] = id_counts.get(id, 0) + 1

        # Get the ids of the bottom three minimum counts
        bottom_three_min_ids = sorted(id_counts, key=lambda k: id_counts[k])[:3]

        # Return the product of the 3 least frequently occurring ids
        return int(bottom_three_min_ids[0]) * int(bottom_three_min_ids[1]) * int(bottom_three_min_ids[2])


def test_part1():
    assert Day(EXAMPLE).part1() == 186276


def test_part2():
    assert Day(EXAMPLE_2).part2() == 193050


if __name__ == "__main__":
    Day.main()
