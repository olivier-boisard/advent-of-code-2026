import os
from copy import deepcopy
from typing import TextIO, Dict, Set


def _solve(net: Dict[int, Set[int]]) -> int:
    while len(net) > 1:
        n2 = deepcopy(net)
        for k, v in net.items():
            if len(v) < 4:
                del n2[k]
                for n2_k, n2_v in n2.items():
                    if k in n2_v:
                        n2[n2_k].remove(k)
        net = n2
    return list(net.keys())[0]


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


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example.txt")) as f:
        example = _parse(f)
    assert _solve(example) == 6

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = _parse(f)
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
