# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  constants.py  |
#   +----------------+
# Package-wide constants.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
from collections.abc import Callable

# local packages
import advent_2026.days.day_01 as d01

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+
DAYS_ROUTER: dict[int, Callable] = {  # main function selector
    1: d01.main,
}

DAYS_RANGE = range(1, len(DAYS_ROUTER) + 1)  # range of days
