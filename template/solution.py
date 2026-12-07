from pathlib import Path

HERE = Path(__file__).parent

EXAMPLE = """\
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(data) -> int:
    return 0


def part2(data) -> int:
    return 0


def test_part1():
    assert part1(parse(EXAMPLE)) == 0


def test_part2():
    assert part2(parse(EXAMPLE)) == 0


if __name__ == "__main__":
    data = parse((HERE / "input.txt").read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
