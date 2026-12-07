---
name: aoc-optimize
description: Coach the user toward the optimal solution of an Advent of Code puzzle they have already solved in this repo. Gives the Big O of their solution and of the best approach, names the algorithms, data structures and other concepts they are missing, and asks guiding questions, without showing code. Writes the optimal code to optimized.py only when the user asks for it. Use when the user says "/aoc-optimize", "what's the best solution to day 1", "how could this be faster", "what's the Big O of my solution", "show me the optimal code for day 1", or similar.
argument-hint: "[day] [year]"
---

# Coach toward the optimal solution

The user wants to learn the concepts that lead to the optimal solution, and to reach it
themselves. Until they ask for the code:

- Do not show code, pseudocode, or a step-by-step recipe for this puzzle.
- Do not write `optimized.py`.
- Never change the user's `solution.py`.

Naming a concept and explaining what it is in general is fine. Applying it to the puzzle is the
user's job.

If the user's request already asks for the code ("show me the optimal code for day 1"), do steps
1 to 4, then go to step 7.

## 1. Pick the day

- Use the arguments if given: `/aoc-optimize 1` or `/aoc-optimize 1 2025`.
- With no arguments, use the day folder whose `solution.py` was changed most recently:
  `ls -t */day*/solution.py | head -1`.

## 2. Check what is solved

Ask the user whether both parts are solved, unless they already said so. If only Part 1 is
solved, cover only Part 1 and say nothing about Part 2.

## 3. Understand the problem and the input

- Read the user's `<year>/day<DD>/solution.py`.
- Fetch `https://adventofcode.com/<year>/day/<day>` with WebFetch for the Part 1 text. Part 2 is
  only visible when logged in: work it out from the user's `part2` and tests, and ask the user
  to paste the Part 2 text if it is unclear.
- Measure the real input locally, so the Big O has concrete sizes: line count, line length, and
  the range of the numbers in it. Never send the input, or anything from it, to an outside
  service.

## 4. Measure the current solution

From the repo root:

- `.venv/bin/pytest -q <year>/day<DD>/solution.py`
- `.venv/bin/python <year>/day<DD>/solution.py`: record both answers as the reference answers.
- Time it: run `time .venv/bin/python <year>/day<DD>/solution.py` 3 times and keep the fastest
  real time.

## 5. Coach

For each part, in this order:

1. **Your solution.** Name the variables (for example n = number of lines, k = largest value).
   Give the time and space complexity, and point to the line or loop that sets it
   (`<year>/day<DD>/solution.py:<line>`). Give the measured time.
2. **The target.** The best time and space complexity you know for this problem, for this
   input's real sizes. If the user's solution already has the best Big O, say so plainly, and
   coach toward the smaller improvements instead: fewer passes, repeated work removed, or a
   better-suited standard-library tool.
3. **Concepts to learn.** Name each algorithm, data structure or technique that the optimal
   solution uses and the user's does not, for example hash map counting, sorting with two
   pointers, prefix sums, binary search, a heap, memoization, BFS, or a set for constant-time
   lookups. For each, say in one or two sentences what it is and what kind of problem it fits,
   in general terms. Add a docs.python.org link where Python has a matching tool
   (`collections.Counter`, `bisect`, `heapq`, `functools.cache`).
4. **Questions to think about.** Two to four questions that point the user toward the insight
   without stating it. For example: "Which work does your inner loop repeat for every line?",
   "What would you need to know in advance to answer each lookup in O(1)?", "Does the order of
   the input matter, and what would sorting it make easy?"

Keep it short. The user should finish reading with something to try.

## 6. Ask the follow-up

Ask with the AskUserQuestion tool:

- **Another hint:** give one more specific hint, still without code: for example which concept
  to apply to which part of the problem. Then ask this follow-up again.
- **Show me the optimal code:** go to step 7.
- **I'll try it myself:** stop. Tell the user to run `/aoc-optimize <day>` again, or ask to
  see the optimal code for this day, whenever they want it.

## 7. Write optimized.py

Only after the user asks for the code. Write `<year>/day<DD>/optimized.py` using the repo
template's shape (read `template/solution.py`), even if the user's file uses an older style:

- the same `EXAMPLE` and `EXAMPLE_2` strings and expected answers as the user's file
- `class Day(Solution[...])` with `parse`, `part1` and `part2`
- a comment above each part giving its time and space complexity and the concept it uses
- the same `test_part1`, `test_part2` and `if __name__ == "__main__": Day.main()` block

Keep it readable. Do not trade clarity for a gain that does not change the Big O or the measured
time. If `optimized.py` already exists, ask before overwriting it.

## 8. Verify and report

- `.venv/bin/pytest -q <year>/day<DD>/optimized.py` must pass.
- `.venv/bin/python <year>/day<DD>/optimized.py` must print the reference answers from step 4.
  If it does not, fix it before reporting.
- Time it the same way as in step 4.

Report a table per part (approach, time complexity, space complexity, measured time) for the
user's solution and for `optimized.py`, the lines in `optimized.py` where each concept from
step 5 appears, and that the answers match.
