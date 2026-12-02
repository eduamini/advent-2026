# ------------------------------------------------------------------------------------ #
#   +------------------+
#   |  advent_2026.py  |
#   +------------------+
# Package entrypoint and day solution selector.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
import argparse
import random
from collections.abc import Callable

# local packages
from advent_2026 import config
from advent_2026.days import DAYS_RANGE, DAYS_ROUTER


# ------------------------------------------------------------------------------------ #
#   +----------------------------+
#   |  FUNCTION: day_selector()  |
#   +----------------------------+
def day_selector() -> Callable:
    """Codebase entrypoint and day solution selector."""

    parser = argparse.ArgumentParser()  # build parser

    # set arguments
    parser.add_argument("-d", "--day", type=int, default=None)
    parser.add_argument("-p", "--profile", action="store_true")
    parser.add_argument("-r", "--rows", type=int, default=None)

    # parse argument
    input_args = parser.parse_args()

    # mutate the shared config module, not a local copy
    if input_args.profile:
        config.PROFILING = True
    if input_args.rows is not None:
        config.MAX_ROWS = input_args.rows

    # else use input args
    if input_args.day:
        if input_args.day not in DAYS_RANGE:  # check that day is in range
            raise ValueError("Input day not in range.")
        else:
            selected_day = input_args.day
    else:
        selected_day = random.choice(DAYS_RANGE)

    return DAYS_ROUTER[selected_day]  # return main function


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
def main() -> None:
    """Entrypoint"""
    day_main = day_selector()  # select main
    day_main()  # run main


# ------------------------------------------------------------------------------------ #
#   +--------------+
#   |  ENTRYPOINT  |
#   +--------------+
if __name__ == "__main__":
    """Package entrypoint, supports both argument and CLI selection menu."""
    main()  # run main
