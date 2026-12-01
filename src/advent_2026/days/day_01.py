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
from dataclasses import dataclass, field
from math import prod
from pathlib import Path

# local packages
from advent_2026.utils import set_input_file


# ------------------------------------------------------------------------------------ #
#   +----------------------+
#   |  CLASS: ContainerID  |
#   +----------------------+
@dataclass
class ContainerID:
    """Unique ID"""

    id: int  # associated id
    count: int = field(init=False)  # number of instances

    #   +------------------------+
    #   |  __mul__(self, other)  |
    #   +------------------------+
    def __mul__(self, other: ContainerID):
        """Multiplication operation override"""
        return self.count * other.count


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
        return [int(line.strip()) for line in puzzle_input]


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
def main() -> None:
    """Day entrypoint"""

    # set and check path of file
    input = set_input_file("day_01.txt")

    # get container ids
    containers = read(input)

    # get unique ids
    container_ids = [ContainerID(current_id) for current_id in set(containers)]

    # update count
    for container_id in container_ids:
        container_id.count = containers.count(container_id.id)

    # sort count
    container_ids.sort(key=lambda i: i.count)

    # print stars
    print(
        f"First star: {prod([container_id.id for container_id in container_ids[-3:]])}"
    )
    print(
        f"Second star: {prod([container_id.id for container_id in container_ids[:3]])}"
    )
