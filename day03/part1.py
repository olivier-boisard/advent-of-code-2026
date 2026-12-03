import math
import os


def _solve(forest: str) -> int:
    n_squares = 0
    forest_side = int(math.sqrt(len(forest)))
    tree_locations = [i for i, c in enumerate(forest) if c == "#"]
    for i, current_tree_index in enumerate(tree_locations):
        for next_tree_index in tree_locations[i + 1:]:
            square_side = next_tree_index - current_tree_index
            if current_tree_index % forest_side + square_side >= forest_side:
                break
            bottom_left_corner_index = current_tree_index + square_side * forest_side
            if bottom_left_corner_index < len(forest):
                bottom_right_corner_index = bottom_left_corner_index + square_side
                if forest[bottom_left_corner_index] == '#' and forest[bottom_right_corner_index] == '#':
                    n_squares += 1
    return n_squares


def _main():
    example_inputs_and_solutions = {
        "#...#"
        "....."
        "....."
        "....."
        "#...#": 1,

        ".#..#"
        "....."
        "....."
        ".#..#"
        ".....": 1,

        "....."
        "....."
        ".##.."
        ".##.."
        ".....": 1,

        "#.###"
        ".##.#"
        "##.##"
        ".#.#."
        ".##.#": 1,

        "#..#"
        ".##."
        ".##."
        "#..#": 2,

        "#...#"
        "....."
        "..#.#"
        "....."
        "#.#.#": 2,

        "#...#.."
        "......."
        "..#...#"
        "......."
        "#...#.."
        "......."
        "..#...#": 2,

        ".##.."
        ".##.#"
        "....."
        "#.##."
        "..##.": 2,

        "#.#.#"
        "....."
        "#.#.#"
        "....."
        "#.#.#": 5,

        "#####"
        "#####"
        "#####"
        "#####"
        "#####": 30

    }

    for i, s in example_inputs_and_solutions.items():
        assert _solve(i) == s

    dirname = os.path.dirname(__file__)
    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = ''.join(f.read().splitlines())
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
