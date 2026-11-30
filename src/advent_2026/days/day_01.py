# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  day_01.py  |
#   +-------------+
# Day 1.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

# local packages
from advent_2026.utils import set_input_file

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: read()  |
#   +--------------------+
def read(puzzle_input_path: Path) -> Any:
    """Basic txt read function

    Args:
        puzzle_input_path (Path): path to puzzle input file

    Returns:
        list[Instruction]: list of instructions
    """
    # open file context menu
    with open(puzzle_input_path) as puzzle_input:
        # inline build of instructions list from lines in file
        return []


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
def main() -> None:
    """Day entrypoint"""

    # set and check path of file
    input = set_input_file("day_01.txt")

    # print stars
    print(f"First star: {1}")
    print(f"Second star: {2}")
