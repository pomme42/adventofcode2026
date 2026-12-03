pattern = "roygbv"


def get_length(content: str) -> int:
    current_index = 0
    for char in content:
        relative_position = current_index % len(pattern)
        distance = (pattern.find(char) - relative_position) % len(pattern)
        if distance == 0:
            distance = len(pattern)
        current_index += distance
    return current_index


def test() -> None:
    for input, expected_result in [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]:
        print(get_length(input), expected_result)


if __name__ == "__main__":
    with open("advent.txt", "r", encoding="utf8") as f:
        content = f.read()[:-1]
    print(f"final result: {get_length(content)}")
