def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def get_pattern_length(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        colours: dict[int, str] = {}
        is_length_valid = True
        for i in range(0, len(barcode)):
            pattern_i = i % length
            if barcode[i] == "?":
                continue
            if colours.get(pattern_i) is None:
                colours[pattern_i] = barcode[i]
            elif colours[pattern_i] != barcode[i]:
                is_length_valid = False
                break
        if is_length_valid:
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
