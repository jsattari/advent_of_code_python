"""Solution for Day 2: Fulminating Farmland."""

# std lib
from dataclasses import dataclass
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

    def part_one(self) -> int:
        """Part one."""

        return 1


if __name__ == "__main__":
    # local
    from utility.helpers import file_finder, list_maker

    # current file path
    curr_file = Path(__file__)

    # open input dataset
    with file_finder(curr_file).open("r", encoding="utf-8") as file:  # type: ignore[union-attr]
        input_dataset = file.read()

    # break data into usable lists
    split_data = list_maker(input_dataset)

    # create solution for the day using class
    dusty_shed_solution = FulminatingFarmland(data=split_data)

    part_one = dusty_shed_solution.part_one()
