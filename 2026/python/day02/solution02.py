import collections
import pathlib

import click

_CURRENT_FILE_PATH = pathlib.Path(__file__).parent
_ROBOT_WAYPOINTS = "roygbv"
_MAX_DISTANCE = len(_ROBOT_WAYPOINTS)


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="input.txt")
def part01(file_name: str):
    program = setup_input(file_name)
    current_index = 0
    distance = 0
    for p in program:
        destination_index = _ROBOT_WAYPOINTS.index(p)
        distance += calculate_distance(current_index=current_index, destination_index=destination_index)
        current_index = destination_index
    print(distance)


@main.command()
@click.option("--file_name", default="input.txt")
def part02(file_name: str):
    program = collections.Counter(setup_input(file_name))
    distance = 0
    current_index = 0
    while program:
        for i in range(_MAX_DISTANCE):
            destination_index = (current_index - i) % _MAX_DISTANCE
            p = _ROBOT_WAYPOINTS[destination_index]

            if program[p] > 0:
                distance += calculate_distance(current_index=current_index, destination_index=destination_index)
                current_index = destination_index
                program[p] -= 1

                if program[p] == 0:
                    del program[p]

                break

    print(distance)


def calculate_distance(current_index: int, destination_index: int) -> int:
    return (destination_index - current_index) % _MAX_DISTANCE or _MAX_DISTANCE


def setup_input(file_name: str) -> str:
    path = _CURRENT_FILE_PATH / file_name
    return path.read_text().strip()
