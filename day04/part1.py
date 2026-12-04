import os
from itertools import product
from typing import List


def _check_pattern_match_barcode(pattern: str, barcode: str) -> bool:
    pattern = list(pattern)
    barcode = list(barcode)
    match = True
    for i, b in enumerate(barcode):
        match = (b == pattern[i % len(pattern)]) or (b == '?')
        if not match:
            break
    return match


def _min_instruction_size(barcode: str) -> int:
    # Address trivial cases
    stripped_barcode = barcode.replace("?", "")
    instruction_set = set(stripped_barcode)
    n_distinct_instructions = len(instruction_set)
    if len(stripped_barcode) == 0 or n_distinct_instructions == 1:
        return 1

    pattern_found = False
    pattern_len = len(instruction_set) - 1
    while not pattern_found:
        pattern_len += 1
        for pattern in product(instruction_set, repeat=pattern_len):
            pattern = ''.join(pattern)
            if len(set(pattern)) < n_distinct_instructions:
                continue
            pattern_found = _check_pattern_match_barcode(pattern, barcode)
            if pattern_found:
                break
        if pattern_found:
            break
    return pattern_len


def _solve(barcodes: List[str]) -> int:
    result = 0
    for barcode in barcodes:
        result += _min_instruction_size(barcode)
    return result


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example_part1.txt")) as f:
        example = [s.strip() for s in f.readlines()]
    assert _solve(example) == 16

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = [s.strip() for s in f.readlines()]
    print(_solve(puzzle_input))


if __name__ == '__main__':
    _main()
