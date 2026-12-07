---
name: aoc-review
description: Review a finished Advent of Code solution in this repo for object-oriented design and idiomatic Python. The user is using Advent of Code to practise Python OOP. Use when the user says "/aoc-review", "review day 7", "review my solution", "how could I make this more OOP", or similar, after they have solved the puzzle.
argument-hint: "[day] [year]"
---

# Review a finished solution

The user is practising Python OOP. The review teaches. It does not solve anything for them.

## 1. Pick the day

- Use the arguments if given: `/aoc-review 7` or `/aoc-review 7 2025`.
- With no arguments, use the day folder whose `solution.py` was changed most recently:
  `ls -t */day*/solution.py | head -1`.

## 2. Check that the puzzle is finished

Ask the user whether both parts are solved, unless they already said so. If only Part 1 is
solved, review only `parse` and `part1`. Say nothing that hints at Part 2, and do not comment on
`part2`.

Run the tests: `.venv/bin/pytest -q <year>/day<DD>`. Report failures, but review anyway.

## 3. Read the code

Read `<year>/day<DD>/solution.py`, and the files in `aoc/` that it uses.

## 4. Review

Give at most 5 findings, most useful first. Each finding has:

- the place, as `<year>/day<DD>/solution.py:<line>`
- the concept, by its usual Python name (for example "frozen dataclass" or "`__iter__`")
- what the current code does, and how the concept would make it clearer, safer or easier to reuse
- a short snippet (up to about 10 lines) that shows the idea on the user's own data model. Do not
  rewrite the whole solution.
- a link to the matching page on docs.python.org

Look for:

- data that would be clearer as a class: values passed around as tuples, dicts or parallel lists
  (a dataclass, often `frozen=True` so it can go in sets and dict keys), fixed sets of options (an
  Enum), and objects that behave like a container or a number (special methods)
- logic in the wrong place: free functions that only work on one type's data (a method),
  parsing that belongs to a type (a `from_text` class method), and values computed again each
  time (a property or `cached_property`)
- classes that do not help: a class with one method and no state, getters and setters that a
  plain attribute or property would replace, and inheritance where composition is simpler.
  Python does not need classes everywhere. Say so when a function is the better choice.
- type hints that are missing or wrong, where they would catch a real mistake
- code that an earlier day also needed. Suggest moving it into the `aoc/` package as a class,
  and name the earlier day.

If the code is already good, say so in one line and give fewer findings.

Do not edit `solution.py` or anything in `aoc/`. The user makes the changes.
