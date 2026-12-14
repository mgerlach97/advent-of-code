import heapq
import math
import pathlib
from collections import deque
from collections.abc import Callable, Hashable, Iterator
from typing import NamedTuple

import click

CURRENT_DIRECTORY = pathlib.Path(__file__).parent

ROBOT = "@"
SHELTER = "S"
OBSTACLE = "#"

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    regions = setup_regions(CURRENT_DIRECTORY / file_name)
    costs = []
    for region in regions:
        total_cost = 0.0
        for robot, shelter in zip(region.robots, region.shelters, strict=True):
            cost = get_astar_cost(
                start=robot,
                goal=shelter,
                neighbour=lambda pos: neighbour(pos, region.board),
                heuristic=lambda x: get_manhattan_distance(x, shelter),
            )
            total_cost += cost
        costs.append(total_cost)
    print(math.prod(costs))


@main.command()
@click.option("--file_name", default="example.txt")
def part02(file_name: str):
    regions = setup_regions(CURRENT_DIRECTORY / file_name)
    costs = []
    for region in regions:
        cost = get_astar_cost(
            start=tuple(region.robots),
            goal=tuple(region.shelters),
            neighbour=lambda x: neighbour_part02(x, region.board),
            heuristic=create_heuristic_part02(tuple(region.shelters), region.board),
        )
        costs.append(cost)
    print(math.prod(costs))


class Region(NamedTuple):
    board: list[list[str]]
    robots: list[tuple[int, int]]
    shelters: list[tuple[int, int]]


Position = tuple[int, int]


def setup_regions(file: pathlib.Path) -> list[Region]:
    regions = []
    for block in file.read_text().strip().split("\n\n"):
        grid = [list(line) for line in block.splitlines()]
        robots = []
        shelters = []
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                if cell == ROBOT:
                    robots.append((i, j))
                elif cell == SHELTER:
                    shelters.append((i, j))
        regions.append(Region(grid, robots, shelters))
    return regions


def get_astar_cost[State: Hashable](
    start: State,
    goal: State,
    neighbour: Callable[[State], Iterator[State]],
    heuristic: Callable[[State], float],
) -> float:
    open_set = [(heuristic(start), 0, start)]
    g_score = {start: 0}
    while open_set:
        _, g, current = heapq.heappop(open_set)
        if current == goal:
            return g
        if g > g_score[current]:
            continue
        for n in neighbour(current):
            tentative_g = g + 1
            if tentative_g < g_score.get(n, math.inf):
                g_score[n] = tentative_g
                heapq.heappush(open_set, (tentative_g + heuristic(n), tentative_g, n))
    return math.inf


def neighbour(pos: Position, grid: list[list[str]]) -> Iterator[Position]:
    height, width = len(grid), len(grid[0])

    i, j = pos
    for di, dj in DIRECTIONS:
        ni, nj = i + di, j + dj
        if 0 <= ni < height and 0 <= nj < width and grid[ni][nj] != OBSTACLE:
            yield ni, nj


def get_manhattan_distance(x: tuple[int, int], y: tuple[int, int]) -> int:
    return abs(x[0] - y[0]) + abs(x[1] - y[1])


def neighbour_part02(positions: tuple[Position, ...], grid: list[list[str]]) -> Iterator[tuple[Position, ...]]:
    height, width = len(grid), len(grid[0])
    for di, dj in DIRECTIONS:
        neighbours = []
        for i, j in positions:
            ni, nj = i + di, j + dj
            if 0 <= ni < height and 0 <= nj < width and grid[ni][nj] != OBSTACLE:
                neighbours.append((ni, nj))
            else:
                neighbours.append((i, j))
        new_state = tuple(neighbours)
        if new_state != positions:
            yield new_state


def create_heuristic_part02(
    shelters: tuple[Position, ...], grid: list[list[str]]
) -> Callable[[tuple[Position, ...]], float]:
    def distance_map(goal: Position, grid: list[list[str]]) -> dict[Position, int]:
        dist = {goal: 0}
        queue = deque([goal])
        while queue:
            current = queue.popleft()
            for n in neighbour(current, grid):
                if n not in dist:
                    dist[n] = dist[current] + 1
                    queue.append(n)
        return dist

    maps = [distance_map(shelter, grid) for shelter in shelters]

    def heuristic_part02(position: tuple[Position, ...]) -> float:
        return max(m.get(p, math.inf) for m, p in zip(maps, position, strict=True))

    return heuristic_part02
