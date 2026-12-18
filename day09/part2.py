import os
from dataclasses import dataclass
from itertools import product
from typing import Tuple, List

import numpy as np


@dataclass
class Connection:
    direction: str
    vector: Tuple[int, int]
    neighbor_traces: List[str]


def _retrieve_candidates(matrix: np.ndarray[str], current_step: int = 0) -> List[Tuple[int, int, str, int]]:
    # noinspection PyTupleAssignmentBalance
    i, j = next(zip(*np.where(matrix == '.')))

    candidates = {"|", "-", "F", "7", "L", "J"}

    traces_with_down_connectors = {"F", "7", "|"}
    traces_with_up_connectors = {"J", "L", "|"}
    traces_with_right_connectors = {"F", "L", "-"}
    traces_with_left_connectors = {"J", "7", "-"}

    if i == 0:
        candidates.difference_update(traces_with_up_connectors)
    elif i == matrix.shape[0] - 1:
        candidates.difference_update(traces_with_down_connectors)

    if j == 0:
        candidates.difference_update(traces_with_left_connectors)
    elif j == matrix.shape[1] - 1:
        candidates.difference_update(traces_with_right_connectors)

    if i > 0:
        neighbor = matrix[i - 1, j]
        if neighbor != '.':
            if neighbor in traces_with_down_connectors:
                candidates.intersection_update(traces_with_up_connectors)
            else:
                candidates.difference_update(traces_with_up_connectors)

    if i < matrix.shape[0] - 1:
        neighbor = matrix[i + 1, j]
        if neighbor != '.':
            if neighbor in traces_with_up_connectors:
                candidates.intersection_update(traces_with_down_connectors)
            else:
                candidates.difference_update(traces_with_down_connectors)

    if j > 0:
        neighbor = matrix[i, j - 1]
        if neighbor != '.':
            if neighbor in traces_with_right_connectors:
                candidates.intersection_update(traces_with_left_connectors)
            else:
                candidates.difference_update(traces_with_left_connectors)

    if j < matrix.shape[1] - 1:
        neighbor = matrix[i, j + 1]
        if neighbor != '.':
            if neighbor in traces_with_left_connectors:
                candidates.intersection_update(traces_with_right_connectors)
            else:
                candidates.difference_update(traces_with_right_connectors)

    assert len(candidates) > 0
    return [(i, j, c, current_step + 1) for c in candidates]


def _solve(puzzle_input: np.ndarray[str]) -> int:
    matrix = puzzle_input.copy()
    matrix = _fill_in_matrix(matrix)
    return _compute_cost(matrix)


def _compute_cost(matrix: np.ndarray[str]) -> int:
    cost = 0
    for i, j in product(range(matrix.shape[0]), range(matrix.shape[1])):
        traces_to_costs = {
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13
        }
        factor = 1 + i + j * 1000
        cost += factor * traces_to_costs.get(matrix[i, j], 0)
    return cost


def _fill_in_matrix(matrix: np.ndarray) -> np.ndarray:
    matrix = matrix.copy()

    _update_matrix_inplace(matrix)
    candidates = _retrieve_candidates(matrix)

    testing_candidates = []
    while np.any(matrix == '.'):
        i, j, t, step = candidates.pop()

        matrix[i, j] = t
        for ir, jr in testing_candidates[step:]:
            matrix[ir, jr] = '.'

        testing_candidates = testing_candidates[:step]
        testing_candidates.append((i, j))
        _update_matrix_inplace(matrix)
        candidates.extend(_retrieve_candidates(matrix, current_step=step))

    return matrix


def _update_matrix_inplace(matrix: np.ndarray[str]):
    connections = [
        Connection(direction="up", vector=(-1, 0), neighbor_traces=["|", "F", "7"]),
        Connection(direction="right", vector=(0, 1), neighbor_traces=["-", "7", "J"]),
        Connection(direction="down", vector=(1, 0), neighbor_traces=["|", "L", "J"]),
        Connection(direction="left", vector=(0, -1), neighbor_traces=["-", "F", "L"]),
    ]
    stop = False
    while not stop:
        n_damaged_traces = np.sum(matrix == '.')
        for i, j in zip(*np.where(matrix == '.')):
            joints = []
            for connection in connections:
                iv = i + connection.vector[0]
                jv = j + connection.vector[1]
                if 0 <= iv < matrix.shape[0] and 0 <= jv < matrix.shape[1]:
                    m_iv_jv = matrix[iv, jv]
                    if m_iv_jv in connection.neighbor_traces or m_iv_jv == '.':
                        joints.append(connection.direction)

            if len(joints) > 2:
                joints = []
                for connection in connections:
                    iv = i + connection.vector[0]
                    jv = j + connection.vector[1]
                    if 0 <= iv < matrix.shape[0] and 0 <= jv < matrix.shape[1]:
                        m_iv_jv = matrix[iv, jv]
                        if m_iv_jv in connection.neighbor_traces:
                            joints.append(connection.direction)
            trace = {
                "right_up": "L",
                "down_up": "|",
                "left_up": "J",
                "down_right": "F",
                "left_right": "-",
                "down_left": "7"
            }.get('_'.join(sorted(joints)), ".")
            matrix[i, j] = trace

        stop = n_damaged_traces == np.sum(matrix == '.')


def _main():
    dirname = os.path.dirname(__file__)

    example_file_to_expected_values = {
        "example_1.txt": 662985,
        "example_3.txt": 2663193
    }

    for filename, v in example_file_to_expected_values.items():
        with open(os.path.join(dirname, filename)) as f:
            # noinspection PyTypeChecker
            example: np.ndarray[str] = np.array([list(l.strip()) for l in f.readlines()])
        assert _solve(example) == v

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        # noinspection PyTypeChecker
        puzzle_input: np.ndarray[str] = np.array([list(l.strip()) for l in f.readlines()])
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
