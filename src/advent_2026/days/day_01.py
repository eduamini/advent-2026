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

# local packages
from advent_2026.profile import profile_simple
from advent_2026.utils import readlines


# ------------------------------------------------------------------------------------ #
#   +----------------------+
#   |  CLASS: ContainerID  |
#   +----------------------+
@dataclass
class ContainerID:
    """Unique ID"""

    _id: int  # associated id
    count: int = field(init=False)  # number of instances


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
@profile_simple
def main() -> None:
    """Day entrypoint"""

    # get container ids
    containers = [int(line) for line in readlines("day_01.txt")]

    # get unique ids
    container_ids = [ContainerID(current_id) for current_id in set(containers)]

    # update count
    for container in container_ids:
        container.count = containers.count(container._id)

    # sort count
    container_ids.sort(key=lambda i: i.count)

    # print stars
    print(f"First star: {prod([container._id for container in container_ids[-3:]])}")
    print(f"Second star: {prod([container._id for container in container_ids[:3]])}")
