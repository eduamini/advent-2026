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

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+
RESOURCES = Path(__file__).resolve().parents[2] / "resources"
"""Pointer to resources folder in root"""


# ------------------------------------------------------------------------------------ #
#   +---------------------------------+
#   |  FUNCTION: readlines(filename)  |
#   +---------------------------------+
def readlines(filename: str, encoding: str = "utf-8", strip: bool = True) -> list[str]:
    """Read file and return lines

    Args:
        filename (str): filename

    Returns:
        list[str]: file lines
    """
    # set and check path of file
    lines = (RESOURCES / filename).read_text(encoding=encoding).splitlines()
    return [line.strip() for line in lines] if strip else lines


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


# ------------------------------------------------------------------------------------ #
#   +---------------------------+
#   |  FUNCTION: ceildiv(a, b)  |
#   +---------------------------+
def ceil(a: int, b: int) -> int:
    """Opposite floor ceil division, ceil(a / b)

    Args:
        a (int): numerator
        b (int): denominator

    Returns:
        int: ceil division
    """
    return -(a // -b)
