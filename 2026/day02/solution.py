from aoc import Solution

EXAMPLE = """\
obbvb
"""

# Replace this if Part 2 gives a different example.
EXAMPLE_2_1 = """\
vrvbvg
"""

EXAMPLE_2_2 = """\
groovyyoyo
"""

EXAMPLE_2_3 = """\
roygbvroygbvroygbv
"""


class Day(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        return text.strip().splitlines()

    def part1(self, data=None) -> int:

        # Create a linked list r -> o -> y -> g -> b -> v
        colors = "roygbv"
        linked_list = {colors[i]: colors[i + 1] for i in range(len(colors) - 1)}
        linked_list[colors[-1]] = colors[0]

        # Start from the the begining of our linked list, r, and traverse until we reach the color.
        # If the color we are traversing to is the same as the color we start on, we should traverse to the next instance of that color.
        # For example, if the input color is 'r', we should go 'r' -> 'o' -> 'y' -> 'g' -> 'b' -> 'v' -> 'r' until we reach 'r' again.
        # Count each step we take.
        steps = 0
        current = 'r'
        for color in (data or self.data[0]):
            while True:
                current = linked_list[current]
                steps += 1
                if current == color:
                    break
        
        return steps
    
    def part2(self) -> int:
        # To maximize the number of steps, we need to prioritize round trips (same color steps),
        # then the furthest possible color. We need to group by color and then sort those groups in the priority
        # of r, v, b, y, g, o.
        sorted_colors = sorted(self.data[0], key=lambda c: "rvbgyo".index(c))

        return self.part1(sorted_colors)


def test_part1():
    assert Day(EXAMPLE).part1() == 16


def test_part2():
    assert Day(EXAMPLE_2_1).part2() == 33
    assert Day(EXAMPLE_2_2).part2() == 55
    assert Day(EXAMPLE_2_3).part2() == 103




if __name__ == "__main__":
    Day.main()
