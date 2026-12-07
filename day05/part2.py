from typing import List, Callable


def _solve(buttons: List[Callable[[int], int]], n_max_digits=4) -> int:
    possible_values = [0]
    idx = 0
    while idx < len(possible_values):
        for button in buttons:
            input_value = possible_values[idx]
            result = button(input_value)
            if result >= 10 ** n_max_digits:
                result = input_value
            if result not in possible_values:
                possible_values.append(result)
        idx += 1

    return sum(possible_values)


def _main():
    example_buttons = [
        lambda x: x * 10 + 9,
        lambda x: x * 9,
        lambda x: x // 2,
        lambda x: int(str(x).replace('1', '9')),
        lambda x: int(oct(x)[2:]),
        lambda x: x // 10
    ]
    assert _solve(example_buttons) == 35332647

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
