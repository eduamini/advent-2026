# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  days.py  |
#   +-----------+
# Days package, contains days selector structure.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
from collections.abc import Callable

# local packages
import advent_2026.days.day_01 as d01
import advent_2026.days.day_02 as d02
import advent_2026.days.day_03 as d03
import advent_2026.days.day_04 as d04

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+
DAYS_ROUTER: dict[int, Callable] = {  # main function selector
    1: d01.main,
    2: d02.main,
    3: d03.main,
    4: d04.main,
}
"""Days selector structure"""


DAYS_RANGE = range(1, len(DAYS_ROUTER) + 1)  # range of days
"""Derived range of available solutions"""
