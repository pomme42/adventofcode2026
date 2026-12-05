import re
from enum import Enum
from queue import Queue
from typing import Any, Callable


class ActionType(Enum):
    APPEND = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BKSP = 5

    @staticmethod
    def is_valid_for_action_type(action: str, action_type: int) -> bool:
        validator_functions: list[Callable[[str], bool]] = [
            lambda action: re.search("\\[\\d+\\]", action) is not None,
            lambda action: "*" in action,
            lambda action: "/" in action,
            lambda action: "->" in action,
            lambda action: action == "[oct]",
            lambda action: action == "[bksp]",
        ]
        return validator_functions[action_type](action)

    def get_data_from_action(self, action: str) -> Any:
        getter_functions: list[Callable[[str], Any]] = [
            lambda action: int(action[1:-1]),
            lambda action: int(action[2:-1]),
            lambda action: int(action[2:-1]),
            lambda action: (
                int(action[1:-1].split("->")[0]),
                int(action[1:-1].split("->")[1]),
            ),
            lambda action: None,
            lambda action: None,
        ]
        return getter_functions[self.value](action)

    def apply_action(self, data: Any, number: int) -> int:
        apply_functions: list[Callable[[Any, int], int]] = [
            lambda data, number: number * 10 + data,
            lambda data, number: number * data,
            lambda data, number: number // data,
            lambda data, number: int(
                str(number).replace(str(data[0]), str(data[1]))
            ),
            lambda data, number: int(oct(number)[2:]),
            lambda data, number: number // 10,
        ]
        return apply_functions[self.value](data, number)

    @staticmethod
    def get_action_type(action: str) -> ActionType:
        for i in range(6):
            if ActionType.is_valid_for_action_type(action, i):
                return ActionType(i)
        raise ValueError(f"action: {action} is not valid")


class Action:
    def __init__(self, action_type: ActionType, data: Any) -> None:
        self.action_type = action_type
        self.data = data

    @staticmethod
    def get_action_from_string(action: str) -> Action:
        action_type = ActionType.get_action_type(action)
        action_data = action_type.get_data_from_action(action)
        return Action(action_type, action_data)

    def apply_action(self, number: int) -> int:
        return self.action_type.apply_action(self.data, number)


def get_content() -> str:
    with open("advent.txt", "r", encoding="utf8") as f:
        return f.read().strip()


def parse_actions(content: str) -> list[Action]:
    return list(
        map(
            Action.get_action_from_string,
            map(lambda action: action.strip(), content.split(" ")),
        )
    )


def bfs(actions: list[Action], max_depth: int = 3) -> dict[int, int]:
    visited_numbers: dict[int, int] = {0: 0}
    queue: Queue[int] = Queue()
    queue.put(0)
    while not queue.empty():
        node = queue.get()
        node_depth = visited_numbers[node]
        if node_depth == max_depth and max_depth > 0:
            continue
        for action in actions:
            new_node = action.apply_action(node)
            if new_node > 9999 or new_node in visited_numbers:
                continue
            visited_numbers[new_node] = node_depth + 1
            queue.put(new_node)
    return visited_numbers


def solve(content: str) -> int:
    return sum(bfs(parse_actions(content), 0).keys())


def main() -> None:
    print(solve(get_content()))


def test() -> None:
    print(solve("""
[9] [*9] [/2] [1->9] [oct] [bksp]
"""))


if __name__ == "__main__":
    test()
    main()
