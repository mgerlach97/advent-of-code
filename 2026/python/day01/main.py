import collections
import pathlib

import click

_CURRENT_FILE_PATH = pathlib.Path(__file__).parent


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="input.txt", type=click.Path(path_type=pathlib.Path))
def part01(file_name: str):
    run_part(file_name=file_name, identifier_function=identify_most_common_ids)


@main.command()
@click.option("--file_name", default="input.txt", type=click.Path(path_type=pathlib.Path))
def part02(file_name: str):
    run_part(file_name=file_name, identifier_function=identify_least_common_ids)


def run_part(file_name: str, identifier_function: collections.abc.Callable[[list[int]], int]):
    ids = _setup_input(_CURRENT_FILE_PATH / file_name)
    print(f"The result is: {identifier_function(ids)}")


def identify_most_common_ids(ids: list[int]) -> int:
    sorted_amount_of_numbers = [id for id, _ in collections.Counter(ids).most_common()]
    if len(sorted_amount_of_numbers) < 3:
        raise ValueError("Not enough numbers to multiply.")
    return sorted_amount_of_numbers[0] * sorted_amount_of_numbers[1] * sorted_amount_of_numbers[2]


def identify_least_common_ids(ids: list[int]) -> int:
    sorted_amount_of_numbers = [id for id, _ in collections.Counter(ids).most_common()]
    if len(sorted_amount_of_numbers) < 3:
        raise ValueError("Not enough numbers to multiply.")
    return sorted_amount_of_numbers[-1] * sorted_amount_of_numbers[-2] * sorted_amount_of_numbers[-3]


def _setup_input(file: pathlib.Path) -> list[int]:
    return list(map(int, file.read_text().strip().splitlines()))
