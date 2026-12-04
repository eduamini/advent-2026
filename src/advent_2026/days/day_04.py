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
from dataclasses import dataclass, field

# local packages
from advent_2026.profile import profile
from advent_2026.utils import readlines


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  CLASS: KnownChar  |
#   +--------------------+
@dataclass
class Char:
    index: int
    char: str

    def __hash__(self) -> int:
        return hash(f"{self.index}{self.char}")


# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  CLASS: Chunk  |
#   +----------------+
@dataclass
class Chunk:
    """Chunk of indexed chars"""

    raw: str
    _chars: set[Char] = field(init=False)

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self) -> None:
        """Post constructor"""
        self._chars = {
            Char(index, char) for index, char in enumerate(self.raw) if char != "?"
        }

    #   +-----------------+
    #   |  __len__(self)  |
    #   +-----------------+
    def __len__(self) -> int:
        """Len override

        Returns:
            int: length of chunk
        """
        return len(self.raw)

    #   +-----------------------+
    #   |  __eq__(self, other)  |
    #   +-----------------------+
    def __eq__(self, other: object) -> bool:
        """Equality override

        Args:
            other (Chunk): other chunk

        Returns:
            bool: are they equal
        """
        if not isinstance(other, Chunk):  # make type checker happy
            raise NotImplementedError
        return self._chars == other._chars  # compare sets

    #   +------------------------------+
    #   |  is_compatible(self, other)  |
    #   +------------------------------+
    def is_compatible(self, other: Chunk) -> bool:
        """Check compatibility based on index

        Args:
            other (Chunk): other chunk

        Returns:
            bool: compatibility based on index
        """
        new_chars = other._chars - self._chars
        return not any(
            new_char.index in [char.index for char in self._chars]
            for new_char in new_chars
        )

    #   +----------------------+
    #   |  merge(self, other)  |
    #   +----------------------+
    def merge(self, other: Chunk) -> None:
        """Merge two chunks

        Args:
            other (Chunk): other chunk to merge
        """
        new_chars = other._chars - self._chars

        # insert in list
        for char in new_chars:
            self.raw = self.raw[: char.index] + char.char + self.raw[char.index + 1 :]
            self._chars.add(char)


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
    _available_chars: set[str] = field(init=False)  # set of available chars
    _dim: int = 0

    #   +-----------------------+
    #   |  __post_init__(self)  |
    #   +-----------------------+
    def __post_init__(self) -> None:
        """Post-constructor"""

        # build available chars and unkown indices from raw
        self._available_chars = set(self.raw) - {"?"}
        self._dim = self._test_dimensions()  # test increasing dimensions

    #   +--------------------------+
    #   |  _test_dimensions(self)  |
    #   +--------------------------+
    def _test_dimensions(self) -> int:

        # if string is just '?', set dimension to 1
        if self._available_chars == 0:
            return 1

        # test growing chunks
        for chunk_width in range(max(len(self._available_chars), 1), len(self.raw) + 1):
            # chunkify string
            chunks = [
                Chunk(self.raw[index : index + chunk_width].ljust(chunk_width, "?"))
                for index in range(0, len(self.raw), chunk_width)
            ]

            # build chunk progressively
            current_chunk = chunks[0]  # extract first chunk and iterate from next
            for next_chunk in chunks[1:]:
                # if chunks are equal, continue
                if current_chunk == next_chunk:
                    continue
                # if chunks are compatible, merge them
                if current_chunk != next_chunk and current_chunk.is_compatible(
                    next_chunk
                ):
                    current_chunk.merge(next_chunk)
                    continue

                # if chunks are not compatible
                else:
                    break

            else:
                return len(current_chunk)

        return len(current_chunk)


# ------------------------------------------------------------------------------------ #
#   +--------------------+
#   |  FUNCTION: main()  |
#   +--------------------+
@profile
def main() -> None:
    """Day entrypoint"""

    # init problem, discard right side of string
    lines = readlines("day_04.txt")

    # solve instructions
    instructions = [Instruction(line) for line in lines]
    big_instruction = Instruction("".join([line for line in lines]))

    # print stars
    print(f"First star: {sum(instruction._dim for instruction in instructions)}")
    print(f"Second star: {big_instruction._dim}")
