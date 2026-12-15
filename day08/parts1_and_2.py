def _solve(seed: str, pwd_start: int, pwd_length: int, offset: int = 0) -> str:
    current_string = seed
    step = 0
    pwd_start += offset
    while len(current_string) <= pwd_start + pwd_length:
        current_string += current_string[step:step + step + 1][::-1]
        step += 1
    return current_string[pwd_start - 1:pwd_start + pwd_length - 1]


def _main():
    # Part 1
    assert _solve("abcde", 60, 8) == "dceacbed"
    print("Part 1:", _solve("qwdbpkgr", 1614, 16))

    # Part 2
    # assert _solve("abcde", 60, 8, offset=100000000000000) == "dceacbed"
    # print("Part 2:", _solve("qwdbpkgr", 1614, 16))


if __name__ == '__main__':
    _main()
