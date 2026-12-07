# Advent of Code

Python solutions for [Advent of Code](https://adventofcode.com/).

## Setup

Requirements: macOS, Python 3.14 (the version in `.python-version`), VS Code.

1. Run `./setup.sh`.
2. Run `code .`.

`setup.sh` creates `.venv`, installs `requirements.txt`, adds VS Code's `code` command to the
PATH, and installs the VS Code extensions: Python, the Python debugger, and the local AoC
Helper. It is safe to run again.

## Layout

```
<year>/day<DD>/solution.py   code and example tests for one day
<year>/day<DD>/input.txt     puzzle input (ignored by git; AoC asks that inputs stay private)
template/solution.py         template copied for each new day
new_day.py                   creates a day folder from the template
tools/vscode-aoc/            AoC Helper extension: opens puzzles in the Integrated Browser
.claude/skills/new-day/      the /new-day skill for Claude Code
```

Contents of `solution.py`:

- `EXAMPLE`: the example input from the puzzle text.
- `parse`: converts the input text into data.
- `part1`, `part2`: return the answers.
- `test_part1`, `test_part2`: compare each part's result on `EXAMPLE` with the puzzle's example
  answer.
- Running the file prints both answers for `input.txt`.

## Daily workflow

1. In Claude Code, from this repo, run `/new-day` (today's puzzle) or `/new-day <day> [year]`.
   The skill creates the day folder, fills in the Part 1 example and expected answer, and opens
   VS Code with the puzzle in the Integrated Browser beside the code. For an existing day, it
   reopens the day and leaves the files unchanged.
2. Copy the puzzle input from the puzzle's input link into `input.txt`. On first use, log in to
   Advent of Code in the Integrated Browser tab.
3. Write `parse` and `part1`.
4. Press **Cmd+Shift+B** to run the tests. Repeat steps 3 and 4 until `test_part1` passes.
5. Press **F5** to run on `input.txt`.
6. Enter the answer in the box at the bottom of the puzzle page. Each wrong answer adds a wait
   before the next attempt.
7. After Part 1 is accepted, Part 2 appears on the same page. Put its example and expected
   answer into `EXAMPLE` and `test_part2`.
8. Write `part2`, then do steps 4 to 6 again.

F5 runs in the debugger, so breakpoints work. The Testing panel lists the tests for every day.

## Without Claude Code

```sh
python new_day.py <day> [year]     # create the day folder
pytest <year>/day<DD>              # run the example tests
python <year>/day<DD>/solution.py  # run on the input
```
