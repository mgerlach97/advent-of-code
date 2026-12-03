import pathlib

import click

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent
_TREE = "#"


def _setup_input(file_name: str) -> list[str]:
    input_file = _CURRENT_DIRECTORY / file_name
    return input_file.read_text().strip().splitlines()


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="input.txt")
def part01(file_name: str):
    print(count_squares(_setup_input(file_name)))


@main.command()
@click.option("--file_name", default="input.txt")
def part02(file_name: str):
    print(count_rotated_squares(_setup_input(file_name)))


def count_squares(area: list[str]) -> int:
    count = 0
    for i in range(len(area)):
        for j in range(len(area[i])):
            if area[i][j] == _TREE:
                for d in range(1, min(len(area) - i, len(area[i]) - j)):
                    count += area[i + d][j + d] == _TREE and area[i][j + d] == _TREE and area[i + d][j] == _TREE
    return count


def count_rotated_squares(area: list[str]) -> int:
    height = len(area)
    width = len(area[0])
    count = count_squares(area)
    for i in range(height):
        for j in range(width):
            if area[i][j] == _TREE:
                for ii in range(i + 1, height):
                    for jj in range(j + 1, width):
                        if area[ii][jj] == _TREE:
                            di = ii - i
                            dj = jj - j
                            corners = (
                                (i + di, j + dj),
                                (i + di + dj, j + dj - di),
                                (i + dj, j - di),
                            )
                            if all(
                                0 <= c1 < height and 0 <= c2 < width and area[c1][c2] == _TREE for c1, c2 in corners
                            ):
                                count += 1
    return count
