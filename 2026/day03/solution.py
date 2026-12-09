from aoc import Solution

EXAMPLE_1_1 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

EXAMPLE_1_2 = """\
#...#
.....
..#.#
.....
#.#.#
"""

EXAMPLE_1_3 = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

EXAMPLE_1_4 = """\
#####
#####
#####
#####
#####
"""

# Replace this if Part 2 gives a different example.
EXAMPLE_2_1 = """\
.#...
....#
.....
#....
...#.
"""

EXAMPLE_2_2 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

TREE = "#"

class Day(Solution[list[list[str]]]):
    def parse(self, text: str) -> list[list[str]]:
        # Turn the input text into a grid using lists of lists, so that 0,0 is the top left, x increases to the right and y increases downward.
        return [list(line) for line in text.strip().splitlines()]

    def part1(self) -> int:
        tree_map = self.data

        # A square has 4 equal sides, so in relation to the top-left corner of a square at (x,y) with sides length k,
        # The other corners should be at (x+k, y), (x, y+k), and (x+k, y+k).

        square_count = 0

        # Iterate over every section of the map
        for y in range(len(tree_map)):
            for x in range(len(tree_map[0])):
                # If we are at a tree
                if tree_map[y][x] == TREE:
                        # See if there is a tree to the right, to the bottom, directly diagonal
                        for k in range(1, min(len(tree_map) - y, len(tree_map[0]) - x)):
                            if (tree_map[y][x+k] == TREE and
                                tree_map[y+k][x] == TREE and
                                tree_map[y+k][x+k] == TREE):
                                # Found a square of size k
                                square_count += 1

        return square_count

    def part2(self) -> int:
        tree_map = self.data
        square_count = 0
        height = len(tree_map)
        width = len(tree_map[0])

        # To see a rotated square, when check a tree, we need to also understand k in terms of direction as well as length.

        # Iterate over every section of the map
        for y in range(height):
            for x in range(width):
                # Find a tree to act as the starting corner of a potential square
                if tree_map[y][x] == TREE:
                    # Restrict direction to dx > 0, dy >= 0 so each square is counted exactly once
                    for dy in range(height - y):
                        for dx in range(1, width - x):
                            x2, y2 = x + dx, y + dy
                            if tree_map[y2][x2] == TREE:
                                # Build the other two corners of the potential rotated square
                                x3, y3 = x - dy, y + dx
                                x4, y4 = x2 - dy, y2 + dx
                                # Check if there are trees at those corners
                                if (0 <= x3 < width and 0 <= y3 < height and
                                    0 <= x4 < width and 0 <= y4 < height):
                                    if tree_map[y3][x3] == TREE and tree_map[y4][x4] == TREE:
                                        square_count += 1

        return square_count


def test_part1():
    assert Day(EXAMPLE_1_1).part1() == 1
    assert Day(EXAMPLE_1_2).part1() == 2
    assert Day(EXAMPLE_1_3).part1() == 5
    assert Day(EXAMPLE_1_4).part1() == 30


def test_part2():
    assert Day(EXAMPLE_2_1).part2() == 1
    assert Day(EXAMPLE_2_2).part2() == 6


if __name__ == "__main__":
    Day.main()
