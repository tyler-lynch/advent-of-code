# Advent of Code

Python solutions for [Advent of Code](https://adventofcode.com/).

## Setup

Requires macOS, Python 3.14 and VS Code.

```sh
./setup.sh   # creates .venv, installs dependencies and VS Code extensions
code .
```

## Layout

```
<year>/day<DD>/solution.py   EXAMPLE, parse, part1, part2 and the example tests
<year>/day<DD>/input.txt     puzzle input (ignored by git)
template/                    copied for each new day
tools/vscode-aoc/            extension that opens puzzles in VS Code
.claude/skills/new-day/      the /new-day skill
```

## Workflow

1. Run `/new-day [day] [year]` in Claude Code. It creates or reopens the day and opens the code
   and puzzle in VS Code.
2. Paste the puzzle input into `input.txt`.
3. Write `parse` and `part1`. Run the tests with **Cmd+Shift+B**.
4. Run on the input with **F5**. Submit the answer on the puzzle page.
5. Add the Part 2 example and answer to `EXAMPLE` and `test_part2`, then repeat 3–4 for `part2`.

Without Claude Code: `python new_day.py <day> [year]`, `pytest <year>/day<DD>`,
`python <year>/day<DD>/solution.py`.
