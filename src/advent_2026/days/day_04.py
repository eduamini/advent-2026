# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  day_04.py  |
#   +-------------+
# Day 4.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
import itertools
import re
from dataclasses import dataclass, field

# local packages
from advent_2026.profile import profile_simple
from advent_2026.utils import ceil, readlines


# ------------------------------------------------------------------------------------ #
#   +----------------------+
#   |  CLASS: Instruction  |
#   +----------------------+
@dataclass
class Instruction:
    #   +--------------+
    #   |  properties  |
    #   +--------------+
    raw: str  # raw input string (right stripped)
    found_patterns: list[str] = field(default_factory=list)  # found repeating patterns
    _unkown_indices: list[int] = field(init=False)  # indices of unkown chars
    _available_chars: set[str] = field(init=False)  # set of available chars

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self) -> None:
        """Post-constructor"""

        # build available chars and unkown indices from raw
        self._available_chars = set(self.raw) - {"?"}
        self._unkown_indices = (
            [match.start() for match in re.finditer(r"\?", self.raw)]
            if "?" in self.raw
            else []
        )

        # check groups of known chars, and if zero or one stop early
        groups = list(filter(lambda string: string, self.raw.split("?")))
        if len(groups) == 0:
            self.found_patterns.append("r")
        elif len(groups) == 1:
            self.found_patterns.extend(
                [self._find_smallest_pattern_from_start(groups.pop())]
            )

        else:
            all_possible_strings = self._unkown_combinatorics()
            self.found_patterns.extend(
                [
                    self._find_smallest_pattern_from_start(elem)
                    for elem in all_possible_strings
                ]
            )

    #   +---------------------------------------------+
    #   |  _find_smallest_pattern_from_start(string)  |
    #   +---------------------------------------------+
    def _find_smallest_pattern_from_start(self, string: str) -> str:
        """Find smallest repeating pattern in string (from start)

        Args:
            string (str): input string
            min_pattern_length (int): minimum pattern size

        Returns:
            str: smallest pattern
        """
        # early stop if string and available chars are equal
        if len(self._available_chars) == len(string):
            return string

        # iterate lengths of substrings
        for substring_width in range(len(self._available_chars), len(string) + 1):
            pattern = string[:substring_width]  # extract substring pattern

            # create patterned string
            patterned_string = (pattern * ceil(len(string), substring_width))[
                : len(string)
            ]

            # if match, break loop
            if patterned_string == string:
                break

        return pattern

    #   +-------------------------------------------------------------+
    #   |  fill_spots(string, unkown_chars_indices, available_chars)  |
    #   +-------------------------------------------------------------+
    def _unkown_combinatorics(self) -> list[str]:
        """Find all possible strings given the unkowns and the available set of chars

        Returns:
            list[str]: list of all possible combinations
        """
        string_list = list(self.raw)  # convert string to list
        combined_strings = []  # init empty string of possible combinations

        # iterate over possible combinations
        for unkown_combination in itertools.product(
            "".join(self._available_chars), repeat=len(self._unkown_indices)
        ):
            # iterate over current combination to build combined string
            for index, unkown_chars in zip(self._unkown_indices, unkown_combination):
                string_list[index] = unkown_chars  # substitute chars

            combined_strings.append("".join(string_list))  # append combined string

        return combined_strings  # return list of combined strings


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
@profile_simple
def main() -> None:
    """Day entrypoint"""

    # init problem, discard right side of string
    instructions = [Instruction(line.rstrip("?")) for line in readlines("day_04.txt")]
    first_star = sum(
        [
            min([len(pattern) for pattern in instruction.found_patterns])
            for instruction in instructions
        ]
    )

    # print stars
    print(f"First star: {first_star}")
    print(f"Second star: {2}")
