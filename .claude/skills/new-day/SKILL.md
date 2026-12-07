---
name: new-day
description: Set up a new Advent of Code day in this repo. Creates the day folder from the template, fetches the public puzzle page, and fills the example input and Part 1 expected answer into solution.py. Use when the user says "/new-day", "set up day 7", "start today's puzzle", or similar.
argument-hint: "[day] [year]"
---

# Set up a new Advent of Code day

The user solves the puzzles themselves. Do not write or suggest any solution code, and do not
describe an approach to the puzzle. Only do the setup below.

## 1. Pick the day and year

- Use the arguments if given: `/new-day 7` or `/new-day 7 2025`.
- With no arguments, use today's date in US Eastern time, because puzzles unlock at midnight
  Eastern: `TZ=America/New_York date +"%Y %m %d"`. If the month is not December, ask the user
  which day and year they want.
- Do not set up a puzzle date that is in the future in US Eastern time. Tell the user when it
  unlocks.

## 2. Create the folder

From the repo root:

```sh
.venv/bin/python new_day.py <day> <year>
```

If it reports that the folder already exists, stop and tell the user. Do not overwrite their work.

## 3. Fill in the example

Fetch `https://adventofcode.com/<year>/day/<day>` with WebFetch. Ask for the Part 1 example
input verbatim in a code block, and the expected Part 1 answer for that example.

In `<year>/day<DD>/solution.py`:

- Put the example input in the `EXAMPLE` string, between `"""\` and `"""`. Keep it exact,
  including leading spaces and blank lines. End it with a newline.
- Replace the `0` in `test_part1` with the expected answer. Leave `test_part2` as it is: Part 2
  is only visible after the user solves Part 1 while logged in.

Some puzzles give several small examples, or examples whose whitespace matters (grids, ASCII
art). If the example is unclear, or if the fetch result might have changed the whitespace, tell
the user to check `EXAMPLE` against the puzzle page.

If the page fetch fails (for example, the puzzle is not unlocked or that year has fewer days),
keep the folder and tell the user to fill in the example manually.

## 4. Open the editor and the puzzle

Open the repo as the VS Code workspace, with the new day's files. Use the repo's absolute path,
so this works from any directory. If the repo is already open in a window, VS Code reuses that
window.

```sh
root=$(git rev-parse --show-toplevel)
code "$root" "$root/<year>/day<DD>/solution.py" "$root/<year>/day<DD>/input.txt"
```

If `code` is not found, use `open -a "Visual Studio Code" "$root"` and tell the user to run
`./setup.sh`.

Then open the puzzle in the user's default browser, where they are logged in and can get the
input and submit answers:

```sh
open "https://adventofcode.com/<year>/day/<day>"
```

## 5. Report

Tell the user, in a few lines:

- the folder that was created
- the puzzle link: `https://adventofcode.com/<year>/day/<day>`
- to paste their input from `https://adventofcode.com/<year>/day/<day>/input` into
  `<year>/day<DD>/input.txt`, which is open in VS Code. The skill cannot download it, because the input needs the user's
  login.
- in VS Code: Cmd+Shift+B tests against the example, F5 runs (and debugs) on the input
