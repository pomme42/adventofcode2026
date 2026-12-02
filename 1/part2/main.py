from collections import Counter
from functools import reduce
from operator import mul


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def solve(content: str) -> int:
    return reduce(
        mul,
        map(
            lambda x: x[0],
            sorted(
                Counter(map(int, content.split("\n"))).items(),
                key=lambda x: x[1],
            )[:3],
        ),
    )


def main() -> None:
    print(solve(get_content()))


if __name__ == "__main__":
    main()
