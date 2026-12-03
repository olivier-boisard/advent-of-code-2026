import math
import os
from functools import partial
from itertools import chain
from typing import Tuple


def _index_to_location(index: int, side: int) -> Tuple[int, int]:
    return index % side, index // side


def _location_to_index(l: Tuple[int, int], side: int) -> int:
    return l[1] * side + l[0]


def _add_vectors(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]


def _solve(forest: str) -> int:
    n_squares = 0
    forest_side = int(math.sqrt(len(forest)))
    tree_locations = [i for i, c in enumerate(forest) if c == "#"]
    index_to_location = partial(_index_to_location, side=forest_side)
    location_to_index = partial(_location_to_index, side=forest_side)
    for i, current_tree_index in enumerate(tree_locations):
        for next_tree_index in tree_locations[i + 1:]:
            current_tree_location = index_to_location(current_tree_index)
            next_tree_location = index_to_location(next_tree_index)
            path_top_left_to_top_right_corner = (
                next_tree_location[0] - current_tree_location[0],
                next_tree_location[1] - current_tree_location[1]
            )
            if path_top_left_to_top_right_corner[0] > 0:
                path_top_right_to_bottom_right_corner = (
                    -path_top_left_to_top_right_corner[1],
                    path_top_left_to_top_right_corner[0]
                )
                path_bottom_right_to_bottom_left_corner = (
                    -path_top_left_to_top_right_corner[0],
                    -path_top_left_to_top_right_corner[1]
                )

                bottom_right_corner_location = _add_vectors(next_tree_location, path_top_right_to_bottom_right_corner)
                bottom_left_corner_location = _add_vectors(
                    bottom_right_corner_location,
                    path_bottom_right_to_bottom_left_corner
                )

                if all(0 <= e < forest_side for e in chain(bottom_right_corner_location, bottom_left_corner_location)):
                    bottom_right_corner_index = location_to_index(bottom_right_corner_location)
                    bottom_left_corner_index = location_to_index(bottom_left_corner_location)
                    if forest[bottom_right_corner_index] == '#' and forest[bottom_left_corner_index] == '#':
                        n_squares += 1

    return n_squares


def _main():
    example_inputs_and_solutions = {
        "#...#"
        "....."
        "....."
        "....."
        "#...#": 1,

        ".#..."
        "....#"
        "....."
        "#...."
        "...#.": 1,

        "..#.."
        "....."
        "#...#"
        "....."
        "..#..": 1,

        "....#.."
        "......."
        "#......"
        "......."
        "......#"
        "......."
        "..#....": 1,

        "#..#..#"
        "......."
        "......."
        "#..#..#"
        "......."
        "......."
        "#..#..#": 6,

        "..#...."
        "....#.."
        ".#....#"
        "...#..."
        "#....#."
        "..#...."
        "....#..": 6,

        "#.###"
        ".##.#"
        "##.##"
        ".#.#."
        ".##.#": 5,

        "#######"
        "#######"
        "#######"
        "#######"
        "#######"
        "#######"
        "#######": 196
    }

    for i, s in example_inputs_and_solutions.items():
        assert _solve(i) == s, f"Error with {i}"

    dirname = os.path.dirname(__file__)
    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = ''.join(f.read().splitlines())
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
