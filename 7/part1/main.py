Point = tuple[tuple[int, int] | str, None | str]


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def parse_content(content: str) -> dict[str, Point]:
    points: dict[str, Point] = {}
    for line in content.split("\n"):
        line_content = line.strip().split(" ")
        if len(line_content) == 4:
            x, y = map(int, line_content[3].split(","))
            points[line_content[0]] = ((x, y), None)
        if len(line_content) == 5:
            x, y = map(int, line_content[2].split(","))
            points[line_content[0]] = ((x, y), line_content[4])
        if len(line_content) == 6:
            points[line_content[0]] = (line_content[3], line_content[5])
    return points


def get_middle_of_two_points(
    a: tuple[int, int], b: tuple[int, int]
) -> tuple[int, int]:
    xa, ya = a
    xb, yb = b
    return ((xa + xb) // 2, (ya + yb) // 2)


def get_value_of_point(
    points: dict[str, Point], point_name: str
) -> tuple[int, int]:
    if points[point_name][1] is None:
        return points[point_name][0]  # type: ignore [return-value]
    if type(points[point_name][0]) is tuple:
        v = get_value_of_point(
            points, points[point_name][1]  # type: ignore [arg-type]
        )
        point_value = (
            points[point_name][0][0] + v[0],  # type: ignore [operator]
            points[point_name][0][1] + v[1],  # type: ignore [operator]
        )
        points[point_name] = (point_value, None)
        return point_value
    a = get_value_of_point(
        points, points[point_name][0]  # type: ignore [arg-type]
    )
    b = get_value_of_point(
        points, points[point_name][1]  # type: ignore [arg-type]
    )
    middle = get_middle_of_two_points(a, b)
    points[point_name] = (middle, None)
    return middle


def solve(content: str) -> tuple[int, int]:
    points = parse_content(content)
    return get_value_of_point(points, "SHOVEL")


def main() -> None:
    print(solve(get_content()))


def test() -> None:
    print(solve("""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()))


if __name__ == "__main__":
    test()
    main()
