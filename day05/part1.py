from functools import reduce
from itertools import product
from typing import List, Callable


def _solve(buttons: List[Callable[[int], int]], n_pressed_buttons: int = 3) -> int:
    results = []
    for combination in product(buttons, repeat=n_pressed_buttons):
        results.append(reduce(lambda x, f: f(x), combination, 0))
    return sum(set(results))


def _main():
    example_buttons = [
        lambda x: x * 10 + 9,
        lambda x: x * 9,
        lambda x: x // 2,
        lambda x: int(str(x).replace('1', '9')),
        lambda x: int(oct(x)[2:]),
        lambda x: x // 10
    ]
    assert _solve(example_buttons) == 4268

    puzzle_input = [
        lambda x: int(str(x).replace('0', '9')),
        lambda x: int(oct(x)[2:]),
        lambda x: int(str(x).replace('1', '9')),
        lambda x: x * 6,
        lambda x: x * 10 + 7,
        lambda x: x // 10,
        lambda x: x * 10 + 5,
        lambda x: x * 9,
        lambda x: x // 2,
    ]
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
