from queue import Queue

Graph = dict[int, list[int]]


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


def compute_costs_from_corner(
    graph: Graph, corner: int, costs: dict[int, int]
) -> dict[int, int]:
    queue: Queue[tuple[int, int]] = Queue()
    queue.put((corner, 0))
    while not queue.empty():
        current_node, cost = queue.get()
        if current_node in costs and costs[current_node] <= cost:
            continue
        costs[current_node] = cost
        for node in graph[current_node]:
            queue.put((node, cost + 1))
    return costs


def solve(content: str) -> int:
    graph = parse_content(content)
    costs: dict[int, int] = {}
    for corner in get_corners(graph):
        compute_costs_from_corner(graph, corner, costs)
    return max(costs.items(), key=lambda x: x[1])[0]


def main() -> None:
    print(solve(get_content()))


def test() -> None:
    print(solve("""
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()))


if __name__ == "__main__":
    test()
    main()
