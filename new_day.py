"""Create a folder for a puzzle day from the template.

Usage: python new_day.py <day> [year]
Example: python new_day.py 7        -> 2026/day07/
         python new_day.py 1 2025   -> 2025/day01/
"""

import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    day = int(sys.argv[1])
    year = int(sys.argv[2]) if len(sys.argv) > 2 else date.today().year

    target = ROOT / str(year) / f"day{day:02d}"
    if target.exists():
        sys.exit(f"{target.relative_to(ROOT)} already exists")

    shutil.copytree(ROOT / "template", target)
    (target / "input.txt").touch()
    print(f"Created {target.relative_to(ROOT)}/")
    print(f"Puzzle: https://adventofcode.com/{year}/day/{day}")


if __name__ == "__main__":
    main()
