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
from collections.abc import Callable

# external pakcages
from pick import pick

# local packages
from advent_2026.constants import DAYS_RANGE, DAYS_ROUTER


# ------------------------------------------------------------------------------------ #
#   +----------------------------+
#   |  FUNCTION: day_selector()  |
#   +----------------------------+
def day_selector() -> Callable:
    """Codebase entrypoint and day solution selector."""

    # build parser and set "day" argument
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--day", type=int, required=False, default=None)

    # parse argument
    input_args: argparse.Namespace = parser.parse_args()

    # if day is not selected, build and run selector
    if input_args.day == None:
        # setup selector
        title = "Please select a day"
        options = ["Day " + str(number) for number in DAYS_RANGE]

        # extract selected item
        selected_day_tuple: tuple[str, int] = pick(options, title, indicator="->")
        selected_day = next(
            int(s) for s in selected_day_tuple[0].split() if s.isdigit()
        )

    # else use input args
    else:
        # check that day is in range
        if input_args.day not in DAYS_RANGE:
            raise ValueError("Input day not in range.")
        else:
            selected_day = input_args.day

    return DAYS_ROUTER[selected_day]  # return main function


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
def main() -> None:
    """Script entrypoint"""
    day_main = day_selector()  # select main
    day_main()  # run main


# ------------------------------------------------------------------------------------ #
#   +--------------+
#   |  ENTRYPOINT  |
#   +--------------+
if __name__ == "__main__":
    """Package entrypoint, supports both argument and CLI selection menu."""
    main()  # run main
