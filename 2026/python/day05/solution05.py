import itertools
import pathlib
from collections import deque

import click

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    buttons = _setup_input(_CURRENT_DIRECTORY / file_name)
    combinations = {calculate(combo) for i in range(1, 4) for combo in itertools.product(buttons, repeat=i)}
    print(sum(combinations))


@main.command()
@click.option("--file_name", default="example.txt")
def part02(file_name: str):
    buttons = _setup_input(_CURRENT_DIRECTORY / file_name)
    print(sum(_find_all_possible_values(buttons)))


def _setup_input(file: pathlib.Path) -> list[str]:
    return file.read_text().strip().split(" ")


def calculate(buttons: list[str]) -> int:
    result = 0
    for button in buttons:
        result = use_button(result, button)
    return result


def use_button(result: int, button: str) -> int:
    button = button.strip("[]")
    if button.startswith("*"):
        result *= int(button[1:])
    elif button.startswith("/"):
        result //= int(button[1:])
    elif "->" in button:
        old, new = button.split("->")
        result = int(str(result).replace(old, new))
    elif button == "oct":
        result = int(oct(result)[2:])
    elif button == "bksp":
        result = int((str(result)[:-1]) or 0)
    else:
        result = int(f"{result or ''}{button}")
    return result


def _find_all_possible_values(buttons):
    start = 0
    visited = set([start])
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for button in buttons:
            next_val = use_button(current, button)
            if next_val <= 9999:
                if next_val not in visited:
                    visited.add(next_val)
                    queue.append(next_val)
    return visited
