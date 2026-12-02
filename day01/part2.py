import math
import os
from collections import Counter
from typing import List


def _solve(puzzle_input: List[int]) -> int:
    most_common_values = Counter(puzzle_input).most_common()
    return math.prod(v[0] for v in most_common_values[::-1][:3])


def _main():
    example_expected_value = 193050
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example.txt")) as f:
        example = [int(s) for s in f.readlines()]
    assert _solve(example) == example_expected_value

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = [int(s) for s in f.readlines()]
    print(_solve(puzzle_input))


if __name__ == "__main__":
    _main()
