FULL_CELL = "#"


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def solve(content: str) -> int:
    grid = content.split("\n")
    square_counter = 0
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell != FULL_CELL:
                continue
            i = 1
            while y + i < len(grid) and x + i < len(row):
                if [grid[y + i][x + i], grid[y + i][x], grid[y][x + i]] == [
                    FULL_CELL
                ] * 3:
                    square_counter += 1
                i += 1
    return square_counter


def main() -> None:
    print(solve(get_content()))


if __name__ == "__main__":
    main()
