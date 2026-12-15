import os
from typing import List


def _solve(lines: List[str], target: str) -> str:
    locations = {}
    while target not in locations:
        for line in lines:
            split = line.split(' ')
            new_location = split[0]
            if "at" in line:
                locations[new_location] = tuple(int(c) for c in split[-1].split(','))
            elif "from" in line:
                ref = split[-1]
                v = tuple(int(c) for c in split[2].split(','))
                if ref in locations:
                    locations[new_location] = (
                        locations[ref][0] + v[0],
                        locations[ref][1] + v[1]
                    )
                elif new_location in locations:
                    locations[ref] = (
                        locations[new_location][0] + v[0],
                        locations[new_location][1] + v[1]
                    )
            elif "between" in line:
                p = new_location
                q = split[3]
                r = split[5]
                if q in locations and r in locations:
                    locations[p] = tuple((a + b) // 2 for a, b in zip(locations[q], locations[r]))
                elif p in locations and r in locations:
                    locations[q] = tuple(a for a, b in zip(locations[p], locations[r]))
            else:
                raise RuntimeError("Unknown line")
    return f'{locations[target][0]},{locations[target][1]}'


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example.txt")) as f:
        example = [l.strip() for l in f.readlines()]
    assert _solve(example, "SHOVEL") == "10185,13797"

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = [l.strip() for l in f.readlines()]
    print(_solve(puzzle_input, "SHOVEL"))


if __name__ == '__main__':
    _main()
