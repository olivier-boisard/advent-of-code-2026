import os
from typing import TextIO, Dict, Set, Tuple, List


def _parse(f: TextIO) -> Dict[int, Set[int]]:
    net = {}
    for line in f.readlines():
        line = line.strip()
        s = line.split('-')
        start = int(s[0])
        if start not in net:
            net[start] = set()
        for c in s[1].split(','):
            c = int(c)
            if c not in net:
                net[c] = set()
            net[start].update([c])
            net[c].update([start])
    return net


def _solve(net: Dict[int, Set[int]], marker_coordinates: Dict[int, Tuple[int, int]], target_id: int) -> str:
    corner_ids = [k for k, v in net.items() if len(v) == 2]

    # Find axis
    found = False
    flip_axis = False
    corner_idx = 0
    iteration = 0
    m1_r1 = None
    found_x_axis = None
    found_y_axis = None
    while not found:
        x_axis, y_axis = _axis(net, corner_ids[corner_idx])
        if flip_axis:
            x_axis, y_axis = y_axis, x_axis

        v12_r0 = (
            marker_coordinates[2][0] - marker_coordinates[1][0],
            marker_coordinates[2][1] - marker_coordinates[1][1]
        )
        v13_r0 = (
            marker_coordinates[3][0] - marker_coordinates[1][0],
            marker_coordinates[3][1] - marker_coordinates[1][1]
        )
        marker_coordinates_r1 = {}
        for k in marker_coordinates.keys():
            distance_map = _distance_map(net, k)
            x = min(distance_map[node] for node in y_axis)
            y = min(distance_map[node] for node in x_axis)
            marker_coordinates_r1[k] = x, y
        v12_r1 = (
            marker_coordinates_r1[2][0] - marker_coordinates_r1[1][0],
            marker_coordinates_r1[2][1] - marker_coordinates_r1[1][1]
        )
        v13_r1 = (
            marker_coordinates_r1[3][0] - marker_coordinates_r1[1][0],
            marker_coordinates_r1[3][1] - marker_coordinates_r1[1][1]
        )

        found = v12_r0 == v12_r1 and v13_r0 == v13_r1
        if found:
            found_x_axis = x_axis
            found_y_axis = y_axis
        m1_r1 = marker_coordinates_r1[1]
        iteration += 1
        if iteration % 2 == 1:
            flip_axis = True
        else:
            flip_axis = False
            corner_idx += 1

    translation_vector = (
        marker_coordinates[1][0] - m1_r1[0],
        marker_coordinates[1][1] - m1_r1[1]
    )

    distance_map = _distance_map(net, target_id)
    x = min(distance_map[node] for node in found_y_axis)
    y = min(distance_map[node] for node in found_x_axis)

    return f"{translation_vector[0] + x},{translation_vector[1] + y}"


def _axis(net: Dict[int, Set[int]], origin_node_id: int) -> Tuple[List[int], List[int]]:
    visited = []
    to_visit = [origin_node_id]
    first = True
    while len(to_visit) > 0:
        current_node = to_visit.pop(0)
        next_nodes = net[current_node]
        if len(next_nodes) > 2 or first:
            for n in next_nodes:
                n_connections = len(net[n])
                if n_connections < 4 and n not in visited and n not in to_visit:
                    to_visit.append(n)
        visited.append(current_node)
        first = False

    return visited[0::2], [visited[0]] + visited[1::2]


def _distance_map(net: Dict[int, Set[int]], origin_node_id: int) -> Dict[int, int]:
    visited = {}
    to_visit = [origin_node_id]
    to_visit_costs = [0]
    while len(to_visit) > 0:
        current_node = to_visit.pop(0)
        current_cost = to_visit_costs.pop(0)
        for node in net[current_node]:
            if node not in visited and node not in to_visit:
                to_visit.append(node)
                to_visit_costs.append(current_cost + 1)
        visited[current_node] = current_cost
    return visited


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example.txt")) as f:
        example = _parse(f)
    assert _solve(example, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7) == '12,22'

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = _parse(f)
    print(_solve(puzzle_input, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))


if __name__ == '__main__':
    _main()
