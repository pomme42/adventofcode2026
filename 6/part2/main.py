from math import sqrt

Graph = dict[int, list[int]]
Grid = dict[tuple[int, int], int]


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def add_connection_to_graph(graph: Graph, key: int, value: int) -> None:
    if key not in graph:
        graph[key] = []
    graph[key].append(value)


def parse_content(content: str) -> Graph:
    graph: Graph = {}
    lines = map(lambda line: line.split("-"), content.split("\n"))
    for line in lines:
        key = int(line[0])
        for value in map(int, line[1].split(",")):
            add_connection_to_graph(graph, key, value)
            add_connection_to_graph(graph, value, key)
    return graph


def get_corners(graph: Graph) -> list[int]:
    return list(
        map(
            lambda item: item[0],
            filter(lambda item: len(item[1]) <= 2, graph.items()),
        )
    )


def get_distance_between_points(
    a: tuple[int, int], b: tuple[int, int]
) -> tuple[int, int]:
    return (a[0] - b[0], a[1] - b[1])


def get_grid_first_row(
    graph: Graph,
) -> tuple[set[int], Grid]:
    corners = get_corners(graph)
    size = int(sqrt(len(graph)))
    grid = {}

    grid[(0, 0)] = corners[0]
    current_node = corners[0]
    visited_squares: set[int] = {current_node}
    for i in range(1, size):
        for node in graph[current_node]:
            if len(graph[node]) <= 3 and node not in visited_squares:
                current_node = node
                grid[(0, i)] = node
                visited_squares.add(node)
                break
    return (visited_squares, grid)


def extend_first_row_grid(
    graph: Graph, visited_squares: set[int], grid: Grid
) -> Grid:
    size = int(sqrt(len(graph)))

    for i in range(size - 1):
        for j in range(size):
            current_node = grid[(i, j)]
            for node in graph[current_node]:
                if node not in visited_squares:
                    grid[(i + 1, j)] = node
                    visited_squares.add(node)
                    break
    return grid


def get_grid(content: str) -> Grid:
    graph = parse_content(content)
    visited_squares, grid = get_grid_first_row(graph)
    return extend_first_row_grid(graph, visited_squares, grid)


def rotate_grid(grid: Grid) -> Grid:
    new_grid = {}
    size = int(sqrt(len(grid)))
    for (x, y), value in grid.items():
        new_grid[(x, y)] = grid[(x, size - y - 1)]
    return new_grid


def get_point_from_grid(grid: Grid, point: int) -> tuple[int, int]:
    return next(filter(lambda item: item[1] == point, grid.items()))[0]


def solve(content: str) -> tuple[int, int]:
    position = (-1, -1)
    grid = get_grid(content)
    for i in range(4):
        if is_grid_valid(grid):
            position = get_point_from_grid(grid, 2026)
            break
        grid = rotate_grid(grid)
        if i == 3:
            raise ValueError("didn't find a solution")

    point = get_point_from_grid(grid, 1)
    vector = get_distance_between_points(position, point)
    return (47 + vector[0], 30 + vector[1])


def get_vectors() -> list[tuple[int, int]]:
    points = [(47, 30), (29, 59), (56, 35)]
    return [
        get_distance_between_points(points[0], points[1]),
        get_distance_between_points(points[1], points[2]),
    ]


def get_real_vectors(grid: Grid) -> list[tuple[int, int]]:
    real_points = [get_point_from_grid(grid, i + 1) for i in range(3)]
    return [
        get_distance_between_points(real_points[0], real_points[1]),
        get_distance_between_points(real_points[1], real_points[2]),
    ]


def is_grid_valid(grid: Grid) -> bool:
    return get_vectors() == get_real_vectors(grid)


def main() -> None:
    print(solve(get_content()))


if __name__ == "__main__":
    main()
