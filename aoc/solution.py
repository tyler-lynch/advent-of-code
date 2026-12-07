import inspect
from abc import ABC, abstractmethod
from pathlib import Path


class Solution[T](ABC):
    """Base class for one day's puzzle.

    A subclass implements parse, part1 and part2. T is the type that parse returns.
    Each instance parses its input once, in __init__, and stores the result in self.data.
    """

    def __init__(self, text: str) -> None:
        self.data: T = self.parse(text)

    @abstractmethod
    def parse(self, text: str) -> T:
        """Convert the raw puzzle input into data."""

    @abstractmethod
    def part1(self) -> int | str:
        """Return the Part 1 answer for self.data."""

    @abstractmethod
    def part2(self) -> int | str:
        """Return the Part 2 answer for self.data."""

    @classmethod
    def main(cls) -> None:
        """Print both answers for the input.txt next to the subclass's file.

        Each part gets its own instance, so a part that changes self.data
        does not affect the other part.
        """
        text = (Path(inspect.getfile(cls)).parent / "input.txt").read_text()
        print("Part 1:", cls(text).part1())
        print("Part 2:", cls(text).part2())
