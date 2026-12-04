"""Solution for Day 4: Perilous Pier."""

# std lib
from dataclasses import dataclass, field
from pathlib import Path
import sys
from typing import Any

# adding sys path for imports
curr_path = Path(__file__).parents[3]
sys.path.append(str(curr_path))


@dataclass
class PerilousPier:
    """Object and methods for Day4: Perilous Pier."""

    data: Any = None
    roygbv_list: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Create a ROYGBV list of elements upon init."""
        self.roygbv_list = list("roygbv")

    def _find_min_instructions(self, barcode: str) -> int:
        """Find minimum steps needed to change barcode."""
        # length of input barcode
        n = len(barcode)

        # try step amounts until we find correct amount of steps (1 is always min)
        for k in range(1, n + 1):
            valid = True
            # set starting point for pattern checks
            for r in range(k):
                seen = None
                # check barcode every k steps to ensure each character meets conditions (fits roygbv pattern, is '?')
                for i in range(r, n, k):
                    # do nothing if missing color (? is wildcard)
                    if barcode[i] != "?":
                        # curr color is seen. if no match with next color, then pattern is not valid... need more steps
                        if seen is None:
                            seen = barcode[i]
                        elif barcode[i] != seen:
                            valid = False
                            break
                # move to next possible amount of instructions
                if not valid:
                    break
            # if all colors meet condition, we have found number of steps
            if valid:
                return k

        return n

    def part_one(self) -> int:
        """Part one solution."""
        # placeholder
        instructions: int = 0

        for barcode in self.data:
            # increment by function result
            instructions += self._find_min_instructions(barcode=barcode)

        return instructions

    def part_two(self) -> int:
        """Part two solution."""

        # combine all barcodes into single barcode
        big_barcode = "".join(self.data)

        # just run successful p1 solution on merged barcode
        return self._find_min_instructions(big_barcode)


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
    perilous_pier_solution = PerilousPier(data=split_data)

    part_one = perilous_pier_solution.part_one()
    part_two = perilous_pier_solution.part_two()

    print(part_one)
    print(part_two)
