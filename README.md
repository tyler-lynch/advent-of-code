# Advent of Code

Overengineered python scaffolding and my solutions for [Advent of Code](https://adventofcode.com/).

## Setup

Requires macOS, Python 3.14 and VS Code.

```sh
./setup.sh
code .
```

## Layout

```
<year>/day<DD>/solution.py   Day class and example tests
<year>/day<DD>/optimized.py  optimal solution, from /aoc-optimize
<year>/day<DD>/input.txt     puzzle input (not in git)
aoc/                         shared classes, incl. the Solution base class
template/                    starting code for each day
tools/vscode-aoc/            opens puzzles in VS Code
.claude/skills/              /aoc, /aoc-review, /aoc-optimize
```

## Workflow with Claude Code

1. `/aoc [day] [year]`: set up or reopen a day.
2. Paste the input into `input.txt`.
3. Write `parse` and `part1`. Test with **Cmd+Shift+B**.
4. Run with **F5** and submit the answer.
5. Add the Part 2 example answer, then repeat 3–4 for `part2`.
6. `/aoc-review`: OOP feedback.
7. `/aoc-optimize`: Big O and concepts for the optimal solution.

## Workflow without Claude Code

1. `.venv/bin/python new_day.py <day> [year]`: create the day folder.
2. Paste the example, its answer and the input into the day's files.
3. Write `parse` and `part1`. Test with `.venv/bin/pytest <year>/day<DD>`.
4. Run with `.venv/bin/python <year>/day<DD>/solution.py` and submit the answer.
5. Add the Part 2 example answer, then repeat 3–4 for `part2`.
