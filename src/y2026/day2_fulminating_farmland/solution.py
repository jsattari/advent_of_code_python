"""Solution for Day 2: Fulminating Farmland."""

# std lib
from dataclasses import dataclass, field
from pathlib import Path
import sys
from typing import Any

# adding sys path for imports
curr_path = Path(__file__).parents[3]
sys.path.append(str(curr_path))


@dataclass
class FulminatingFarmland:
    """Object and methods for Day2: Fulminating Farmland."""

    data: Any = None
    roygbv_list: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Create a ROYGBV list of elements upon init."""
        self.roygbv_list = list("roygbv")

    def part_one(self) -> int:
        """Part one."""
        # placeholder
        total_distance = 0

        # bookends
        prev, curr = 0, 0

        for c in self.data:
            # get idx of current color
            curr = self.roygbv_list.index(c)

            # calculate distance using modulus because we will loop over 'roygbv'
            distance = (curr - prev) % 6

            # update... if modulo calc returns 0, then it means we wrapped around and touched each letter therefore 6 steps
            total_distance += 6 if distance == 0 else distance

            # set bookends
            prev = curr

        return total_distance

    def part_two(self) -> int:
        """Part two."""
        # reorder roygbv list to arrage for longest possible distance between characters
        longest_distances = list("rvbgyo")

        # placeholder
        new_data = ""

        for color in longest_distances:
            # count amount of times color appears in input dataset, add to new data str
            new_data += color * self.data.count(color)

        # reuse solution from part one again to get distance
        # placeholder
        total_distance = 0

        # bookends
        prev, curr = 0, 0

        for c in list(new_data):
            # get idx of current color
            curr = self.roygbv_list.index(c)

            # calculate distance using modulus because we will loop over 'roygbv'
            distance = (curr - prev) % 6

            # update... if modulo calc returns 0, then it means we wrapped around and touched each letter therefore 6 steps
            total_distance += 6 if distance == 0 else distance

            # set bookends
            prev = curr

        return total_distance


if __name__ == "__main__":
    # local
    from utility.helpers import file_finder, list_maker

    # current file path
    curr_file = Path(__file__)

    # open input dataset
    with file_finder(curr_file).open("r", encoding="utf-8") as file:  # type: ignore[union-attr]
        input_dataset = file.read()

    # break data into usable lists
    split_data = list(list_maker(input_dataset)[0])

    # create solution for the day using class
    fulminating_farmland_solution = FulminatingFarmland(data=split_data)

    part_one = fulminating_farmland_solution.part_one()
    part_two = fulminating_farmland_solution.part_two()

    print(part_two)
