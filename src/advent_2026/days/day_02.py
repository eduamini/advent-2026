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
from itertools import pairwise

# local packages
from advent_2026.profile import profile_simple
from advent_2026.utils import readlines

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+
WAYPOINT_PATTERN = "roygbv"
"""Field pattern"""

STARTING_WAYPOINT = "r"
"""Starting pos"""


# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  CLASS: Field  |
#   +----------------+
@dataclass
class Field:
    _waypoint_pattern: str
    _len: int = field(init=False)

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self) -> None:
        self._len = len(self._waypoint_pattern)

    #   +---------------------------+
    #   |  find(self, instruction)  |
    #   +---------------------------+
    def find(self, instruction: str) -> int:
        return self._waypoint_pattern.find(instruction)


# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  CLASS: Robot  |
#   +----------------+
@dataclass
class Robot:
    _current_pos: int = 0
    _movement: int = 0

    #   +----------------------------------+
    #   |  move(self, field, instruction)  |
    #   +----------------------------------+
    def move(self, field: Field, instruction: str) -> None:

        # get next position and update movement
        field_pos = field.find(instruction)

        # conditional to update position
        if field_pos - self._current_pos > 0:
            self._movement += field_pos - self._current_pos
        else:
            self._movement += field._len - self._current_pos + field_pos

        # update current position
        self._current_pos = field_pos

    #   +-------------------------------------------+
    #   |  set_initial_pos(self, initial_waypoint)  |
    #   +-------------------------------------------+
    def set_initial_pos(self, field: Field, initial_waypoint: str) -> None:
        self._current_pos = field.find(initial_waypoint)


# ------------------------------------------------------------------------------------ #
#   +-------------------------------------------------------------------------+
#   |  FUNCTION: compute_rearranged_instructions(instructions, starting_pos)  |
#   +-------------------------------------------------------------------------+
def compute_rearranged_instructions(
    instructions: str, field: Field, starting_pos: str
) -> int:
    """For a given set of instructions, compute the optimally re-arranged set directly

    Args:
        instructions (str): string of instruction
        field (Field): field pattern to navigate
        starting_pos (str): starting position

    Returns:
        int: movement
    """

    # get available waypoints, sorted according to orignal pattern
    available_waypoints = "".join(
        sorted(set(instructions), key=field._waypoint_pattern.index)
    )

    # compute jumps
    jumps = [
        field.find(waypoint_2) - field.find(waypoint_1)
        for waypoint_1, waypoint_2 in pairwise(available_waypoints)
    ]

    return len(field._waypoint_pattern) * (len(instructions) - len(jumps)) + sum(
        [len(field._waypoint_pattern) - jump for jump in jumps]
    )


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
@profile_simple
def main() -> None:
    """Day entrypoint"""

    # init problem
    instructions = readlines("day_02.txt").pop()
    robot, field = Robot(), Field(WAYPOINT_PATTERN)

    # set robot starting position
    robot.set_initial_pos(field, STARTING_WAYPOINT)

    # move robot
    for instruction in instructions:
        robot.move(field, instruction)

    # print stars
    print(f"First star: {robot._movement}")
    print(
        f"Second star: {compute_rearranged_instructions(instructions, field, STARTING_WAYPOINT)}"
    )
