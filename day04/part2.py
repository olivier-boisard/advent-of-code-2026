import os


def _min_instruction_size(barcode: str) -> int:
    program_size = 1
    match = False
    while not match:
        for step in range(program_size):
            s = barcode[step::program_size]
            ref_idx = 0
            while s[ref_idx] == '?':
                ref_idx += 1
                if ref_idx == len(s):
                    break

            if ref_idx == len(s):
                match = True
            else:
                match = all([c == '?' or c == s[ref_idx] for c in s])

            if not match:
                program_size += 1
                break
    return program_size


def _main():
    dirname = os.path.dirname(__file__)

    with open(os.path.join(dirname, "example_part2.txt")) as f:
        example = ''.join([s.strip() for s in f.readlines()])
    assert _min_instruction_size(example) == 16

    with open(os.path.join(dirname, "puzzle_input.txt")) as f:
        puzzle_input = ''.join([s.strip() for s in f.readlines()])
    print(_min_instruction_size(puzzle_input))


if __name__ == '__main__':
    _main()
