# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  day_03.py  |
#   +-------------+
# Day 3.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
import re
from dataclasses import dataclass, field

# local packages
from advent_2026.profile import profile_simple
from advent_2026.utils import readlines


# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  CLASS: Coord  |
#   +----------------+
@dataclass
class Coord:
    """Coordinate class"""

    #   +--------------+
    #   |  properties  |
    #   +--------------+
    x: int  # x coord
    y: int  # y coord

    #   +------------------------+
    #   |  __add__(self, other)  |
    #   +------------------------+
    def __add__(self, other: Coord) -> Coord:
        """Summation overload

        Args:
            other (Coord): other coordinate

        Returns:
            Coord: coordinate sum
        """
        return Coord(other.x + self.x, other.y + self.y)

    #   +------------------------+
    #   |  __sub__(self, other)  |
    #   +------------------------+
    def __sub__(self, other: Coord) -> Coord:
        """Subtraction overload

        Args:
            other (Coord): other coordinate

        Returns:
            Coord: coordinate difference
        """
        return Coord(other.x - self.x, other.y - self.y)

    #   +------------------+
    #   |  __hash__(self)  |
    #   +------------------+
    def __hash__(self) -> int:
        """Hashing overload

        Returns:
            int: hash of coordinate tuple
        """
        return hash((self.x, self.y))

    #   +-----------------------------+
    #   |  rotate_90_clockwise(self)  |
    #   +-----------------------------+
    def rotate_90_clockwise(self) -> Coord:
        """If coord identifies a vector, implementation of 90° vector rotation

        Returns:
            Coord: rotated coordinate
        """
        temp_x_pos = self.x  # store temporary int

        # invert and negate
        self.x = self.y
        self.y = -temp_x_pos

        return self  # return self


# ------------------------------------------------------------------------------------ #
#   +---------------+
#   |  CLASS: Grid  |
#   +---------------+
@dataclass
class Grid:
    """Grid object, collection of coordinates plus size"""

    #   +--------------+
    #   |  properties  |
    #   +--------------+
    raw: list[str]  # raw input, to be parsed into list of coords
    size: tuple[int, int] = field(init=False)  # width x height of grid
    _grid: set[Coord] = field(init=False)  # list of coords

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self) -> None:
        """Post init to parse relevant attributes"""
        self.size = (len(self.raw[0]), len(self.raw))  # get size from raw

        # get list of coords from raw
        self._grid = {
            Coord(line_index, tree.start())
            for line_index, line in enumerate(self.raw)
            for tree in re.finditer("#", line)
        }

    #   +------------------+
    #   |  __call__(self)  |
    #   +------------------+
    def __call__(self) -> set[Coord]:
        """Overload call to return just grid

        Returns:
            list[Coord]: list of coordinates
        """
        return self._grid


# ------------------------------------------------------------------------------------ #
#   +-----------------+
#   |  CLASS: Square  |
#   +-----------------+
@dataclass(eq=True)
class Square:
    """Class for square objects, defined by set of coordinates."""

    #   +--------------+
    #   |  properties  |
    #   +--------------+
    coords: set[Coord]  # coords stored as set
    is_aligned: bool = field(init=False, compare=False)  # boolean of aligned vs not

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self):
        """Analyze if aligned"""
        self.is_aligned = (
            len({coord.x for coord in self.coords}) == 2
            and len({coord.y for coord in self.coords}) == 2
        )


# ------------------------------------------------------------------------------------ #
#   +-----------------------+
#   |  CLASS: SquareSearch  |
#   +-----------------------+
@dataclass
class SquareSearch:
    """Class for performing square search of grid"""

    #   +--------------+
    #   |  properties  |
    #   +--------------+
    grid: Grid  # list of coordinates candidates for squares
    _found_squares: list[Square] = field(default_factory=list)  # list of found squares

    #   +--------------------------------+
    #   |  clockwise_walk(self, coords)  |
    #   +--------------------------------+
    def _clockwise_walk(self, coords: list[Coord]) -> None:
        """Recursive function to walk vertices of candidate square

        Args:
            coords (list[Coord]): list of coordinates, increased at each iter
        """

        # compute next candidate point rotating the first 90 degrees:
        next_coord = coords[-1] + (coords[-2] - coords[-1]).rotate_90_clockwise()

        # early stop if next coord is out of bounds
        if (
            not 0 <= next_coord.x <= self.grid.size[0]
            or not 0 <= next_coord.y <= self.grid.size[1]
        ):
            return

        # check presence and length of coords
        if next_coord in self.grid() and len(coords) == 3:
            new_square = Square({*coords + [next_coord]})  # build new square

            # if square actually new, append
            if new_square not in self._found_squares:
                self._found_squares.append(new_square)

            return

        # if in middle of iterations, recurse
        elif next_coord in self.grid():
            self._clockwise_walk(coords + [next_coord])
            return

        # stop iteration
        else:
            return

    #   +---------------------+
    #   |  search_grid(self)  |
    #   +---------------------+
    def search_grid(self) -> list[Square]:
        """Wrapper function of recursive search, start recursive loop for each coord

        Returns:
            list[Square]: list of found squares
        """

        [  # list comprehension for None returning method execution
            self._clockwise_walk([coord, next_coord])
            for next_coord in self.grid()
            for coord in self.grid()
            if coord != next_coord
        ]

        # return attribute of list of squares
        return self._found_squares


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
@profile_simple
def main() -> None:
    """Day entrypoint"""

    # init problem
    input = readlines("day_03.txt")

    # build grid of coords
    grid = Grid(input)

    # build search object and perform grid search
    search = SquareSearch(grid)
    found_squares = search.search_grid()

    # print stars
    print(
        f"First star: {sum(found_square.is_aligned for found_square in found_squares)}"
    )
    print(f"Second star: {len(found_squares)}")
