# ------------------------------------------------------------------------------------ #
#   +------------+
#   |  utils.py  |
#   +------------+
# Utility functions and classes.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
from pathlib import Path

# local packages
from advent_2026.exceptions import FileNotFound


# ------------------------------------------------------------------------------------ #
#   +--------------------------------------+
#   |  FUNCTION: set_input_file(filename)  |
#   +--------------------------------------+
def set_input_file(filename: str) -> Path:
    """Build file path and check it

    Args:
        filename (str): filename

    Returns:
        Path: full resolved path
    """
    # set and check path of file
    input = (Path(__file__).resolve().parents[2] / "resources" / filename).resolve()
    if not input.is_file():
        raise FileNotFound("File does not exist.")

    return input


# ------------------------------------------------------------------------------------ #
#   +--------------------------+
#   |  FUNCTION: argmax(nums)  |
#   +--------------------------+
def argmax(nums: list[int]) -> int:
    """Return index of maximum value in list of integers

    Args:
        nums (list[int]): list of integers

    Returns:
        int: argmax
    """
    return max(range(len(nums)), key=nums.__getitem__)
