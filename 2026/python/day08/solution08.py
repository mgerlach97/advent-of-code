import math
import pathlib
from typing import NamedTuple

import click

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    situation = _setup_input_part01(_CURRENT_DIRECTORY / file_name)
    step = 1
    min_length = situation.password_start + situation.password_length
    word = situation.seed
    while len(word) < min_length:
        word += word[step - 1 : 2 * step - 1][::-1]
        step += 1

    print(word[situation.password_start - 1 : situation.password_start + situation.password_length - 1])


@main.command()
@click.option("--file_name", default="example.txt")
def part02(file_name: str):
    situation = _setup_input_part02(_CURRENT_DIRECTORY / file_name)
    word = ""
    for i in range(situation.password_start - 1, situation.password_start + situation.password_length - 1):
        word += get_char(situation.seed, i)
    print(word)


def get_char(seed: str, target: int) -> str:
    length = len(seed)
    while target >= length:
        step = math.ceil((-1 + math.sqrt(1 + 8 * (target + 1 - length))) / 2)
        start = length + (step - 1) * step // 2
        target = 2 * (step - 1) - (target - start)
    return seed[target]


class Situation(NamedTuple):
    seed: str
    password_start: int
    password_length: int


def _setup_input_part01(file: pathlib.Path) -> Situation:
    content = file.read_text().splitlines()
    return Situation(
        seed=content[0].split()[1],
        password_start=int(content[1].split()[2]),
        password_length=int(content[2].split()[2]),
    )


def _setup_input_part02(file: pathlib.Path) -> Situation:
    content = file.read_text().splitlines()
    return Situation(
        seed=content[0].split()[1],
        password_start=int(content[1].split()[2]) + 100_000_000_000_000,
        password_length=int(content[2].split()[2]),
    )
