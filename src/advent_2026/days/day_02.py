# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  day_02.py  |
#   +-------------+
# Day 2.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
from dataclasses import dataclass, field
from math import prod
from pathlib import Path
from typing import Any, Literal

# local packages
from advent_2026.utils import set_input_file


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: read()  |
#   +--------------------+
def read(puzzle_input_path: Path) -> list[int]:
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

    # get container ids
    temp = read(input)

    # print stars
    print(f"First star: {}")
    print(f"Second star: {}")
