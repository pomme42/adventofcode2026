pattern = "roygbv"


def get_length(content: str) -> int:
    inputs = sorted(
        list(content),
        key=lambda x: (
            len(pattern) if pattern.find(x) == 0 else pattern.find(x)
        ),
        reverse=True,
    )
    current_index = 0
    for char in inputs:
        relative_position = current_index % len(pattern)
        distance = (pattern.find(char) - relative_position) % len(pattern)
        if distance == 0:
            distance = len(pattern)
        current_index += distance
    return current_index


def test() -> None:
    for input, expected_result in [
        ("rybryb", 32),
        ("rvvvbg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ]:
        print(get_length(input), expected_result)


if __name__ == "__main__":
    test()
    with open("advent.txt", "r", encoding="utf8") as f:
        content = f.read()[:-1]
    print(f"final result: {get_length(content)}")
