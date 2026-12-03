"""Solution for Day 3: Foggy Forest."""

# std lib
from dataclasses import dataclass, field
from pathlib import Path
import sys
from typing import Any

# adding sys path for imports
curr_path = Path(__file__).parents[3]
sys.path.append(str(curr_path))


@dataclass
class FoggyForest:
    """Object and methods for Day3: Foggy Forest."""

    data: Any = None
    trees: list[tuple[int, int]] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Populates points that contain tree upon init of class."""
        for i in range(0, len(self.data)):
            for j in range(0, len(self.data[i])):
                if self.data[i][j] == "#":
                    self.trees.append((i, j))

        print(f"Found {len(self.trees)} trees within grid")

    def part_one(self) -> int:
        """Part one solution."""
        squares = 0

        unique_trees = set(self.trees)

        for point1 in self.trees:
            for point2 in self.trees:
                x0, y0 = point1
                x1, y1 = point2

                dr = x1 - x0
                dc = y1 - y0

                x2, y2 = x1 + dc, y1 - dr
                x3, y3 = x2 - dr, y2 - dc

                if x0 <= x1 and y0 < y1 and (x2, y2) in unique_trees and (x3, y3) in unique_trees:
                    if x0 == x1:
                        squares += 1

        return squares

    def part_two(self) -> int:
        """Part two solution."""
        squares = 0

        unique_trees = set(self.trees)

        for point1 in self.trees:
            for point2 in self.trees:
                x0, y0 = point1
                x1, y1 = point2

                dr = x1 - x0
                dc = y1 - y0

                x2, y2 = x1 + dc, y1 - dr
                x3, y3 = x2 - dr, y2 - dc

                if x0 <= x1 and y0 < y1 and (x2, y2) in unique_trees and (x3, y3) in unique_trees:
                    squares += 1

        return squares


if __name__ == "__main__":
    # local
    from utility.helpers import file_finder, list_maker

    # current file path
    curr_file = Path(__file__)

    # open input dataset
    with file_finder(curr_file).open("r", encoding="utf-8") as file:  # type: ignore[union-attr]
        input_dataset = file.read()

    # break data into usable lists
    split_data = [list(row) for row in list_maker(input_dataset)]

    # create solution for the day using class
    foggy_forest_solution = FoggyForest(data=split_data)

    part_one = foggy_forest_solution.part_one()
    part_two = foggy_forest_solution.part_two()

    print(part_one)
    print(part_two)
