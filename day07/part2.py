import os
from typing import List

import numpy as np
from numpy.linalg import lstsq


def _solve(lines: List[str], target: str):
    matrix_a_parameters_and_coordinates = []
    matrix_b_parameters_and_coordinates = []
    variables = []
    for i, line in enumerate(lines):
        split = line.split(' ')
        p = split[0]
        if "at" in line:
            coordinates = split[-1].split(',')
            x = int(coordinates[0])
            y = int(coordinates[1])
            if p not in variables:
                variables.append(p)
            a_j = variables.index(p)
            matrix_a_parameters_and_coordinates.append(((i, a_j), 1))
            matrix_b_parameters_and_coordinates.append(((i, 0), x))
            matrix_b_parameters_and_coordinates.append(((i, 1), y))
        elif "from" in line:
            q = split[-1]
            coordinates = split[2].split(',')
            x = int(coordinates[0])
            y = int(coordinates[1])
            for point in [p, q]:
                if point not in variables:
                    variables.append(point)
            matrix_a_parameters_and_coordinates.append(((i, variables.index(p)), 1))
            matrix_a_parameters_and_coordinates.append(((i, variables.index(q)), -1))
            matrix_b_parameters_and_coordinates.append(((i, 0), x))
            matrix_b_parameters_and_coordinates.append(((i, 1), y))
        elif "between" in line:
            q = split[3]
            r = split[5]
            for point in [p, q, r]:
                if point not in variables:
                    variables.append(point)
            matrix_a_parameters_and_coordinates.append(((i, variables.index(p)), 1))
            matrix_a_parameters_and_coordinates.append(((i, variables.index(q)), -0.5))
            matrix_a_parameters_and_coordinates.append(((i, variables.index(r)), -0.5))
        else:
            raise RuntimeError("Unknown line")

    n_variables = len(variables)
    n_equations = len(lines)
    a = np.zeros((n_equations, n_variables))
    b = np.zeros((n_equations, 2))

    for a_ij in matrix_a_parameters_and_coordinates:
        a[a_ij[0][0], a_ij[0][1]] = a_ij[1]

    for b_ij in matrix_b_parameters_and_coordinates:
        b[b_ij[0][0], b_ij[0][1]] = b_ij[1]

    return ','.join(lstsq(a, b)[0][variables.index(target)].round().astype(dtype=int).astype(dtype=str))


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example.txt")) as f:
        example = [l.strip() for l in f.readlines()]
    assert _solve(example, "SHOVEL") == '10185,13797'

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = [l.strip() for l in f.readlines()]
    assert _solve(puzzle_input, "SHOVEL") == "11800,11207"
    print(_solve(puzzle_input, "X"))


if __name__ == '__main__':
    _main()
