import os
from functools import partial


def _rotate_string(s, n):
    return s[n:] + s[:n]


def _compute_walked_distance(program: str, waypoints_pattern: str) -> int:
    walked_distance = 0
    extended_program = _rotate_string(2 * waypoints_pattern, 1)
    for instruction in program:
        distance_to_next_waypoint = extended_program.index(instruction) + 1
        walked_distance += distance_to_next_waypoint
        extended_program = _rotate_string(extended_program, distance_to_next_waypoint)
    return walked_distance


def _main():
    dirname = os.path.dirname(__file__)
    waypoints_pattern = 'roygbv'
    solve = partial(_compute_walked_distance, waypoints_pattern=waypoints_pattern)

    examples_to_expected_results = {
        "obbvb": 16,
        "roygbv": 11,
        "vbgyor": 30,
        "vvvvvv": 35
    }

    for example, expected_result in examples_to_expected_results.items():
        assert solve(example) == expected_result

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = f.readline()
    print(solve(puzzle_input))


if __name__ == "__main__":
    _main()
