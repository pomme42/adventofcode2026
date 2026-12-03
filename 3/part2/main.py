FULL_CELL = "#"


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def is_point_valid(grid: list[str], point: tuple[int, int]) -> bool:
    x, y = point
    if not 0 <= y < len(grid):
        return False
    if not 0 <= x < len(grid[y]):
        return False
    return True


def are_points_valid(grid: list[str], points: list[tuple[int, int]]) -> bool:
    for point in points:
        if not is_point_valid(grid, point):
            return False
    return True


def are_points_filled(grid: list[str], points: list[tuple[int, int]]) -> bool:
    for x, y in points:
        if grid[y][x] != FULL_CELL:
            return False
    return True


def get_points(
    x: int, y: int, sub_grid_size: int, offset: int
) -> list[tuple[int, int]]:
    return [
        (x + offset, y),
        (x + sub_grid_size - 1, y + offset),
        (x, y + sub_grid_size - 1 - offset),
        (
            x + sub_grid_size - 1 - offset,
            y + sub_grid_size - 1,
        ),
    ]


def solve(content: str) -> int:
    grid = content.strip().split("\n")
    squares = set()
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            sub_grid_size = 2
            while y + sub_grid_size - 1 < len(grid):
                for offset in range(0, sub_grid_size - 1):
                    points = get_points(x, y, sub_grid_size, offset)
                    if not are_points_valid(grid, points):
                        continue
                    if not are_points_filled(grid, points):
                        continue
                    squares.add(tuple(sorted(points)))
                sub_grid_size += 1
    return len(squares)


def test() -> None:
    contents = [
        (
            """
#...#
.....
.....
.....
#...#
            """,
            1,
        ),
        (
            """
.#...
....#
.....
#....
...#.
            """,
            1,
        ),
        (
            """
..#..
.....
#...#
.....
..#..
            """,
            1,
        ),
        (
            """
....#..
.......
#......
.......
......#
.......
..#....
            """,
            1,
        ),
        (
            """
.......
.......
.......
#..#..#
.......
.......
#..#..#
            """,
            2,
        ),
        (
            """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
            """,
            6,
        ),
        (
            """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
            """,
            6,
        ),
        (
            """
#.###
.##.#
##.##
.#.#.
.##.#
            """,
            5,
        ),
        (
            """
#######
#######
#######
#######
#######
#######
#######
            """,
            196,
        ),
    ]
    for input, expected_result in contents:
        print(solve(input.strip()), expected_result)


def main() -> None:
    print(solve(get_content()))


if __name__ == "__main__":
    main()
