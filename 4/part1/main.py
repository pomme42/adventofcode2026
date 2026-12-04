def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def is_pattern_length_valid(barcode: str, length: int) -> bool:
    colours: dict[int, str] = {}

    for i, l in enumerate(barcode):
        if l == "?":
            continue
        pattern_i = i % length
        if colours.get(pattern_i) is None:
            colours[pattern_i] = l
        elif colours[pattern_i] != l:
            return False
    return True


def get_pattern_length(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        if is_pattern_length_valid(barcode, length):
            return length
    return len(barcode)


def solve(content: str) -> int:
    return sum(map(get_pattern_length, content.split("\n")))


def main() -> None:
    print(solve(get_content()))


def test() -> None:
    print(solve("""
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""))


if __name__ == "__main__":
    test()
    main()
