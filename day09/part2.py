import copy
import os
from dataclasses import dataclass
from itertools import product
from typing import Tuple, List, Set

import numpy as np


@dataclass
class Connection:
    direction: str
    vector: Tuple[int, int]
    neighbor_traces: List[str]


@dataclass
class Step:
    start_node: Tuple[int, int]
    target_node: Tuple[int, int]
    step_type: str
    step: int

    @property
    def translation(self) -> Tuple[int, int]:
        return (
            self.target_node[0] - self.start_node[0],
            self.target_node[1] - self.start_node[1]
        )


def _retrieve_candidates(matrix: np.ndarray[str]) -> List[List[Set[str]]]:
    candidates = [[set() for _ in range(matrix.shape[0])] for _ in range(matrix.shape[1])]
    traces = {"|", "-", "F", "7", "L", "J"}
    for i, j in product(range(matrix.shape[0]), range(matrix.shape[1])):
        v = matrix[i, j]
        if v == '.':
            candidates[i][j] = traces.copy()
        elif v in traces:
            candidates[i][j] = {v}
    matrix = matrix.copy()

    stop = False
    while not stop:
        previous_candidates = copy.deepcopy(candidates)
        for i, j in zip(*np.where(matrix == '.')):
            cell_candidates = candidates[i][j]
            traces_with_down_connectors = {"F", "7", "|"}
            traces_with_up_connectors = {"J", "L", "|"}
            traces_with_right_connectors = {"F", "L", "-"}
            traces_with_left_connectors = {"J", "7", "-"}

            if i == 0:
                cell_candidates.difference_update(traces_with_up_connectors)
            elif i == matrix.shape[0] - 1:
                cell_candidates.difference_update(traces_with_down_connectors)

            if j == 0:
                cell_candidates.difference_update(traces_with_left_connectors)
            elif j == matrix.shape[1] - 1:
                cell_candidates.difference_update(traces_with_right_connectors)

            if i > 0:
                neighbor = candidates[i - 1][j]
                if len(neighbor) == 0:
                    cell_candidates.difference_update(traces_with_up_connectors)
                elif neighbor.isdisjoint(traces_with_down_connectors):
                    cell_candidates.difference_update(traces_with_up_connectors)
                elif neighbor.issubset(traces_with_down_connectors):
                    cell_candidates.intersection_update(traces_with_up_connectors)

            if i < matrix.shape[0] - 1:
                neighbor = candidates[i + 1][j]
                if len(neighbor) == 0:
                    cell_candidates.difference_update(traces_with_down_connectors)
                elif neighbor.isdisjoint(traces_with_up_connectors):
                    cell_candidates.difference_update(traces_with_down_connectors)
                elif neighbor.issubset(traces_with_up_connectors):
                    cell_candidates.intersection_update(traces_with_down_connectors)

            if j > 0:
                neighbor = candidates[i][j - 1]
                if len(neighbor) == 0:
                    cell_candidates.difference_update(traces_with_left_connectors)
                elif neighbor.isdisjoint(traces_with_right_connectors):
                    cell_candidates.difference_update(traces_with_left_connectors)
                elif neighbor.issubset(traces_with_right_connectors):
                    cell_candidates.intersection_update(traces_with_left_connectors)

            if j < matrix.shape[1] - 1:
                neighbor = candidates[i][j + 1]
                if len(neighbor) == 0:
                    cell_candidates.difference_update(traces_with_right_connectors)
                elif neighbor.isdisjoint(traces_with_left_connectors):
                    cell_candidates.difference_update(traces_with_right_connectors)
                elif neighbor.issubset(traces_with_left_connectors):
                    cell_candidates.intersection_update(traces_with_right_connectors)

            if len(cell_candidates) == 1:
                matrix[i, j] = list(cell_candidates)[0]
        stop = previous_candidates == candidates
    return candidates


def _solve(puzzle_input: np.ndarray[str]) -> int:
    matrix = puzzle_input.copy()
    matrix = _prefill_in_matrix(matrix)
    candidates = _retrieve_candidates(matrix)
    matrix = _craw_fill_matrix(matrix, candidates)
    return _compute_cost(matrix)


def _craw_fill_matrix(matrix: np.ndarray[str], candidates: List[List[Set[str]]]) -> np.ndarray[str]:
    # Crawl
    visited_nodes = []
    visited_traces = []
    next_steps = [
        Step(start_node=(0, 0), target_node=(1, 0), step_type="F", step=0),
        Step(start_node=(0, 0), target_node=(0, 1), step_type="F", step=0),
    ]
    while True:
        step = next_steps.pop()
        current_node = step.start_node

        visited_nodes = visited_nodes[:step.step]
        visited_nodes.append(current_node)

        visited_traces = visited_traces[:step.step]
        visited_traces.append(step.step_type)

        target_i, target_j = step.target_node
        all_candidates = candidates[target_i][target_j]
        filtered_candidates = all_candidates.intersection(
            {
                (-1, 0): {"|", "F", "7"},
                (1, 0): {"|", "L", "J"},
                (0, -1): {"-", "F", "L"},
                (0, 1): {"-", "J", "7"},
            }[step.translation]
        )

        if len(visited_nodes) == (np.sum(matrix != '#') - 1):
            visited_traces.append(list(filtered_candidates)[0])
            visited_nodes.append((target_i, target_j))
            break

        for c in filtered_candidates:
            vectors = {
                "|": [(-1, 0), (1, 0)],
                "-": [(0, -1), (0, 1)],
                "F": [(1, 0), (0, 1)],
                "7": [(1, 0), (0, -1)],
                "L": [(-1, 0), (0, 1)],
                "J": [(-1, 0), (0, -1)]
            }[c]

            added_step = False
            for v in vectors:
                target_target_node = (target_i + v[0], target_j + v[1])

                i_in_grid = 0 <= target_target_node[0] < matrix.shape[0]
                j_in_grid = 0 <= target_target_node[1] < matrix.shape[1]
                target_is_in_grid = i_in_grid and j_in_grid
                if target_target_node not in visited_nodes and target_is_in_grid:
                    added_step = True
                    next_steps.append(
                        Step(
                            start_node=step.target_node,
                            target_node=target_target_node,
                            step_type=c,
                            step=step.step + 1
                        )
                    )

    # Fill out nodes
    matrix = matrix.copy()
    for trace, node in zip(visited_traces, visited_nodes):
        matrix[node[0], node[1]] = trace
    return matrix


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


def _prefill_in_matrix(matrix: np.ndarray) -> np.ndarray:
    matrix = matrix.copy()
    stop = False
    connections = [
        Connection(direction="up", vector=(-1, 0), neighbor_traces=["|", "F", "7"]),
        Connection(direction="right", vector=(0, 1), neighbor_traces=["-", "7", "J"]),
        Connection(direction="down", vector=(1, 0), neighbor_traces=["|", "L", "J"]),
        Connection(direction="left", vector=(0, -1), neighbor_traces=["-", "F", "L"]),
    ]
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
    return matrix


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
