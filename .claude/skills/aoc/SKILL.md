---
name: aoc
description: Set up or reopen an Advent of Code day in this repo. For a new day it creates the day folder from the template and fills the example input and Part 1 expected answer into solution.py. For a day that already exists it leaves the code alone. In both cases it opens VS Code on the repo with the day's files and the puzzle in the Integrated Browser. Use when the user says "/aoc", "set up day 7", "start today's puzzle", "reopen day 3", "open day 3 again", "get me back into yesterday's puzzle", or similar.
argument-hint: "[day] [year]"
---

# Set up or reopen an Advent of Code day

The user solves the puzzles themselves. Do not write or suggest any solution code, and do not
describe an approach to the puzzle. Only do the setup below.

## 1. Pick the day and year

- Use the arguments if given: `/aoc 7` or `/aoc 7 2025`.
- With no arguments, use today's date in US Eastern time, because puzzles unlock at midnight
  Eastern: `TZ=America/New_York date +"%Y %m %d"`. If the month is not December, ask the user
  which day and year they want.
- Do not set up a puzzle date that is in the future in US Eastern time. Tell the user when it
  unlocks.

## 2. Create the folder, or find the existing one

Check the disk, not the conversation. Even in a resumed session that set this day up before,
the user may have changed or deleted files since.

If `<year>/day<DD>/` does not exist, create it from the repo root:

```sh
.venv/bin/python new_day.py <day> <year>
```

If it already exists, do not run `new_day.py` and do not change `solution.py` or `input.txt`.
The only exception: if `EXAMPLE` in `solution.py` is still empty (the line after
`EXAMPLE = """\` is `"""`), do step 3 to fill it in. Otherwise skip step 3 and go to step 4.

## 3. Fill in the example

Fetch `https://adventofcode.com/<year>/day/<day>` with WebFetch. Ask for the Part 1 example
input verbatim in a code block, and the expected Part 1 answer for that example.

In `<year>/day<DD>/solution.py`:

- Put the example input in the `EXAMPLE` string, between `"""\` and `"""`. Keep it exact,
  including leading spaces and blank lines. End it with a newline.
- Replace the `0` in `assert Day(EXAMPLE).part1() == 0` with the expected answer. Leave
  `EXAMPLE_2` and `test_part2` as they are: Part 2 is only visible after the user solves Part 1
  while logged in.

Some puzzles give several small examples, or examples whose whitespace matters (grids, ASCII
art). If the example is unclear, or if the fetch result might have changed the whitespace, tell
the user to check `EXAMPLE` against the puzzle page.

If the page fetch fails (for example, the puzzle is not unlocked or that year has fewer days),
keep the folder and tell the user to fill in the example manually.

## 4. Open the editor and the puzzle

Open the repo as the VS Code workspace, with the day's files. Use the repo's absolute path,
so this works from any directory. If the repo is already open in a window, VS Code reuses that
window.

```sh
root=$(git rev-parse --show-toplevel)
code "$root" "$root/<year>/day<DD>/solution.py" "$root/<year>/day<DD>/input.txt"
```

If `code` is not found, use `open -a "Visual Studio Code" "$root"` and tell the user to run
`./setup.sh`.

Then open the puzzle in VS Code's Integrated Browser, beside the code. The repo's AoC Helper
extension (`tools/vscode-aoc/`) handles this link. Install it first if it is missing:

```sh
code --list-extensions | grep -qx local.aoc-helper || python3 "$root/tools/vscode-aoc/install.py"
open "vscode://local.aoc-helper/puzzle?year=<year>&day=<day>"
```

Run the `open` command after the `code` command, so the link goes to the repo's window. If VS Code
was closed, `code` starts it first. If the user says the puzzle tab did not appear, run the
`open` command again. Do not open the puzzle in the user's default browser.

## 5. Report

Tell the user, in a few lines:

- the folder, and whether it was created now or already existed. For an existing day, say that
  its files were not changed, or that only the empty example was filled in.
- the puzzle link: `https://adventofcode.com/<year>/day/<day>`
- if `input.txt` is empty: to paste their input from
  `https://adventofcode.com/<year>/day/<day>/input` into `<year>/day<DD>/input.txt`, which is
  open in VS Code. The skill cannot download it, because the input needs the user's login.
- that the puzzle is open in the Integrated Browser beside the code. The first time, they log in
  to Advent of Code there, and the login is kept.
- in VS Code: Cmd+Shift+B tests against the example, and F5 runs on the input in the debugger.
