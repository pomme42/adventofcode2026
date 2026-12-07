from typing import Protocol


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


class Point(Protocol):
    name: str
    solution: tuple[int, int] | None

    @staticmethod
    def is_line_valid(line: str) -> bool: ...

    @staticmethod
    def parse_from_line(line: str) -> "Point": ...

    def __init__(self, name: str, x: int, y: int) -> None: ...

    def get_opposites(self) -> list["Point"]: ...

    def solve(
        self, points: dict[str, list["Point"]], path: set[str], max_depth: int
    ) -> tuple[int, int] | None: ...


class AbsolutePoint(Point):
    @staticmethod
    def is_line_valid(line: str) -> bool:
        return len(line.strip().split(" ")) == 4

    @staticmethod
    def parse_from_line(line: str) -> "Point":
        line_content = line.strip().split(" ")
        x, y = map(int, line_content[3].split(","))
        return AbsolutePoint(line_content[0], x, y)

    def __init__(self, name: str, x: int, y: int) -> None:
        self.name = name
        self.solution = (x, y)

    def get_opposites(self) -> list["Point"]:
        return []

    def solve(
        self, points: dict[str, list["Point"]], path: set[str], max_depth: int
    ) -> tuple[int, int] | None:
        return self.solution


class RelativePoint(Point):
    @staticmethod
    def is_line_valid(line: str) -> bool:
        return len(line.strip().split(" ")) == 5

    @staticmethod
    def parse_from_line(line: str) -> "Point":
        line_content = line.strip().split(" ")
        x, y = map(int, line_content[2].split(","))
        return RelativePoint(line_content[0], x, y, line_content[4])

    def __init__(self, name: str, x: int, y: int, other: str) -> None:
        self.name = name
        self.point = (x, y)
        self.other = other
        self.solution: tuple[int, int] | None = None

    def get_opposites(self) -> list["Point"]:
        return [
            RelativePoint(
                self.other, -self.point[0], -self.point[1], self.name
            )
        ]

    def solve(
        self, points: dict[str, list["Point"]], path: set[str], max_depth: int
    ) -> tuple[int, int] | None:
        if self.solution:
            return self.solution
        if len(path) == max_depth:
            return None
        if self.name in path:
            return None
        path.add(self.name)
        others = [
            point.solve(points, path, max_depth)
            for point in points[self.other]
        ]
        others = list(filter(lambda x: x is not None, others))
        if not others:
            path.remove(self.name)
            return None
        result = (
            others[0][0] + self.point[0],  # type: ignore [index]
            others[0][1] + self.point[1],  # type: ignore [index]
        )
        path.remove(self.name)
        self.solution = result
        return result


class BetweenPoint(Point):
    @staticmethod
    def is_line_valid(line: str) -> bool:
        return len(line.strip().split(" ")) == 6

    @staticmethod
    def parse_from_line(line: str) -> "Point":
        line_content = line.strip().split(" ")
        return BetweenPoint(
            line_content[0], line_content[3], line_content[0], line_content[5]
        )

    def __init__(self, name: str, a: str, b: str, c: str) -> None:
        self.name = name
        self.a = a
        self.b = b
        self.c = c
        self.solution: tuple[int, int] | None = None

    def get_opposites(self) -> list["Point"]:
        points: list["Point"] = []
        for name in [self.a, self.b, self.c]:
            if name == self.name:
                continue
            points.append(BetweenPoint(name, self.a, self.b, self.c))
        return points

    def solve(
        self, points: dict[str, list["Point"]], path: set[str], max_depth: int
    ) -> tuple[int, int] | None:
        if self.solution:
            return self.solution
        if len(path) == max_depth:
            return None
        if self.name in path:
            return None
        path.add(self.name)
        if self.name == self.b:
            a = [
                point.solve(points, path, max_depth)
                for point in points[self.a]
            ]
            c = [
                point.solve(points, path, max_depth)
                for point in points[self.c]
            ]
            a = list(filter(lambda x: x is not None, a))
            c = list(filter(lambda x: x is not None, c))
            path.remove(self.name)
            if not a or not c:
                return None
            self.solution = (
                (a[0][0] + c[0][0]) // 2,
                (a[0][1] + c[0][1]) // 2,
            )
            return self.solution
        elif self.name == self.a:
            b = [
                point.solve(points, path, max_depth)
                for point in points[self.b]
            ]
            c = [
                point.solve(points, path, max_depth)
                for point in points[self.c]
            ]
            b = list(filter(lambda x: x is not None, b))
            c = list(filter(lambda x: x is not None, c))
            path.remove(self.name)
            if not b or not c:
                return None
            vector = (b[0][0] - c[0][0], b[0][1] - c[0][1])
            self.solution = (b[0][0] + vector[0], b[0][1] + vector[1])
            return self.solution
        elif self.name == self.c:
            a = [
                point.solve(points, path, max_depth)
                for point in points[self.a]
            ]
            b = [
                point.solve(points, path, max_depth)
                for point in points[self.b]
            ]
            a = list(filter(lambda x: x is not None, a))
            b = list(filter(lambda x: x is not None, b))
            path.remove(self.name)
            if not a or not b:
                return None
            vector = (b[0][0] - a[0][0], b[0][1] - a[0][1])
            self.solution = (b[0][0] + vector[0], b[0][1] + vector[1])
            return self.solution
        path.remove(self.name)
        return None


def parse_content(content: str) -> dict[str, list[Point]]:
    points: dict[str, list[Point]] = {}
    point_types: list[type[Point]] = [
        AbsolutePoint,
        RelativePoint,
        BetweenPoint,
    ]
    for line in content.split("\n"):
        for point_type in point_types:
            if point_type.is_line_valid(line):
                point = point_type.parse_from_line(line)
                if points.get(point.name):
                    points[point.name].append(point)
                else:
                    points[point.name] = [point]
                for opposite in point.get_opposites():
                    if points.get(opposite.name):
                        points[opposite.name].append(opposite)
                    else:
                        points[opposite.name] = [opposite]
    return points


def get_value_of_point(
    points: list[Point], point_name: str
) -> tuple[int, int]:
    return (0, 0)


def solve(content: str) -> tuple[int, int]:
    points = parse_content(content)
    while True:
        for key in points.keys():
            [point.solve(points, set(), 1) for point in points[key]]
        shovel = [point.solve(points, set(), 10) for point in points["X"]]
        shovel = list(filter(lambda x: x is not None, shovel))

        if shovel and shovel[0]:
            return shovel[0]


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
    # test()
    main()
