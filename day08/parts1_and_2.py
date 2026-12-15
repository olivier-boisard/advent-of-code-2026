def _solve(seed: str, pwd_start: int, pwd_length: int, offset: int = 0) -> str:
    password = []
    for i in range(pwd_start + offset, pwd_start + offset + pwd_length):
        i -= 1
        while i >= len(seed):
            # Find step where this index appears
            step = 0
            extended_string_length = len(seed)
            while extended_string_length <= i:
                step += 1
                extended_string_length += step

            # Find character index
            i = step + extended_string_length - i - 2
        password.append(seed[i])

    return ''.join(password)


def _main():
    # Part 1
    assert _solve("abcde", 60, 8) == "dceacbed"
    print("Part 1:", _solve("qwdbpkgr", 1614, 16))

    # Part 2
    assert _solve("abcde", 60, 8, offset=100000000000000) == "edebcaac"
    print("Part 2:", _solve("qwdbpkgr", 1614, 16, offset=100000000000000))


if __name__ == '__main__':
    _main()
