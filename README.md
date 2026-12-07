# Advent of Code

Python solutions for [Advent of Code](https://adventofcode.com/).

## Setup

```sh
./setup.sh
```

This creates `.venv`, installs `requirements.txt`, and on macOS puts VS Code's `code`
command on your PATH and installs the Python extensions. Then open the repo with `code .`.

## VS Code

- **F5** runs the open `solution.py` on `input.txt` in the debugger.
- **Cmd+Shift+B** runs the open file's tests against the example.
- The Testing panel lists every day's example tests.

## Daily workflow

```sh
python new_day.py 7          # creates 2026/day07/ from template/
```

1. Paste your puzzle input into `2026/day07/input.txt` (git ignores it).
2. Paste the puzzle's example into `EXAMPLE` and set the expected answers in `test_part1` and `test_part2`.
3. Write `parse`, `part1` and `part2` in `solution.py`.

```sh
pytest 2026/day07              # check against the example
python 2026/day07/solution.py  # run on your input
```
