import pathlib
from collections import deque

import click
import numpy as np

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    instructions = _setup_input(_CURRENT_DIRECTORY / file_name)
    positions = {}
    queue = deque(instructions)
    while "SHOVEL" not in positions:
        current = queue.popleft()
        if "at" in current:
            node, _, _, position = current.split()
            positions[node] = list(map(int, position.split(",")))
            continue
        elif "+" in current or "-" in current:
            node, _, dist, _, origin = current.split()
            if origin in positions:
                dx, dy = list(map(int, dist.split(",")))
                positions[node] = (positions[origin][0] + dx, positions[origin][1] + dy)
                continue
        elif "between" in current:
            node, _, _, o1, _, o2 = current.split()
            if o1 in positions and o2 in positions:
                p1 = positions[o1]
                p2 = positions[o2]
                positions[node] = (int((p1[0] + p2[0]) / 2), int((p1[1] + p2[1]) / 2))
                continue
        queue.append(current)
    print(positions["SHOVEL"])


@main.command()
@click.option("--file_name", default="example.txt")
def part02(file_name: str):
    instructions = _setup_input(_CURRENT_DIRECTORY / file_name)
    names = set()
    for instruction in instructions:
        match instruction.split():
            case node, _, _, _:  # at
                names.add(node)
            case node, _, _, _, origin:  # from
                names.add(node)
                names.add(origin)
            case node, _, _, a, _, b:  # between
                names.add(node)
                names.add(a)
                names.add(b)
    idx = {n: i for i, n in enumerate(names)}
    n = len(names)
    m = len(instructions)

    A = np.zeros((m, n))
    bx = np.zeros(m)
    by = np.zeros(m)

    for row, instruction in enumerate(instructions):
        match instruction.split():
            case node, _, _, pos:  # at
                x, y = map(int, pos.split(","))
                A[row, idx[node]] = 1
                bx[row] = x
                by[row] = y
            case node, _, dist, _, origin:  # from
                dx, dy = map(int, dist.split(","))
                A[row, idx[node]] = 1
                A[row, idx[origin]] = -1
                bx[row] = dx
                by[row] = dy
            case node, _, _, a, _, b:  # between
                A[row, idx[node]] = 2
                A[row, idx[a]] = -1
                A[row, idx[b]] = -1

    x, *_ = np.linalg.lstsq(A, bx, rcond=None)
    y, *_ = np.linalg.lstsq(A, by, rcond=None)
    positions = {name: (round(x[i]), round(y[i])) for i, name in enumerate(names)}
    print(positions["SHOVEL"])
    print(positions["X"])


def _setup_input(file: pathlib.Path) -> list[str]:
    return file.read_text().strip().splitlines()
