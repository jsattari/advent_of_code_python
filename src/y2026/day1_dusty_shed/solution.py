"""Solution for Day 1: Dusty Shed."""

# std lib
from dataclasses import dataclass
import heapq
import math
from pathlib import Path
import sys
from typing import Any

# adding sys path for imports
curr_path = Path(__file__).parents[3]
sys.path.append(str(curr_path))


@dataclass
class DustyShed:
    """Object and methods for Day1: Dusty Shed."""

    data: Any = None

    def part_one(self) -> int:
        """Part one."""
        # placeholder for value counts
        counter: dict[str, int] = {}

        for val in self.data:
            # increment object in counter
            counter[str(val)] = counter.get(str(val), 0) + 1

        # create a heap object
        heap = [(-val, key) for key, val in counter.items()]

        heapq.heapify(heap)

        three_most_recurring = [int(key) for val, key in heapq.nsmallest(3, heap)]

        # multiply all values together
        return math.prod(three_most_recurring)

    def part_two(self) -> int:
        """Part two."""
        # placeholder for value counts
        counter: dict[str, int] = {}

        for val in self.data:
            # increment object in counter
            counter[str(val)] = counter.get(str(val), 0) + 1

        # create a heap object
        heap = [(-val, key) for key, val in counter.items()]

        heapq.heapify(heap)

        three_least_recurring = [int(key) for val, key in heapq.nlargest(3, heap)]

        # multiply all values together
        return math.prod(three_least_recurring)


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
    dusty_shed_solution = DustyShed(data=split_data)

    part_one = dusty_shed_solution.part_one()

    part_two = dusty_shed_solution.part_two()

    print(part_two)
