import pathlib

import click

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent
_WILDCARD = "?"


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="input.txt")
def part01(file_name: str):
    codes = _setup_input_part01(_CURRENT_DIRECTORY / file_name)
    print(sum((_determine_shortest_instruction(code) for code in codes)))


@main.command()
@click.option("--file_name", default="input.txt")
def part02(file_name: str):
    code = _setup_input_part02(_CURRENT_DIRECTORY / file_name)
    print(_determine_shortest_instruction(code))


def _setup_input_part01(file: pathlib.Path) -> list[str]:
    return file.read_text().strip().splitlines()


def _setup_input_part02(file: pathlib.Path) -> str:
    return "".join(_setup_input_part01(file))


def _determine_shortest_instruction(code: str) -> int:
    max_length = len(code)
    for length in range(1, max_length + 1):
        groups = [set() for _ in range(length)]
        for i, c in enumerate(code):
            if c != _WILDCARD:
                groups[i % length].add(c)
                if len(groups[i % length]) > 1:
                    break
        else:
            return length
    return max_length
