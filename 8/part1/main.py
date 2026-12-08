def get_i_from_index(index: int, seed_length: int) -> int:
    i = 0
    counter = seed_length
    while counter < index:
        i += 1
        counter += i
    if i == 0:
        return index
    (i, i + i)
    return i


def solve(seed: str, start: int, length: int) -> str:
    print(get_i_from_index(start + length, len(seed)))
    i = 0
    while len(seed) <= length + start:
        e = i + i + 1
        seed = seed + seed[i:e][::-1]
        i += 1
    start -= 1
    end = start + length
    print(seed)
    return seed[start:end]


def main() -> None:
    print(get_i_from_index(1489 + 16, len("ndsmjrhf")))
    print(solve("ndsmjrhf", 1489, 16))


def test() -> None:
    print(solve("abcde", 60, 8))


if __name__ == "__main__":
    test()
    main()
