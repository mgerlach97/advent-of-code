import heapq
import pathlib
from collections import deque
from collections.abc import Iterator

import click

CURRENT_DIRECTORY = pathlib.Path(__file__).parent

NORTH = "N"
SOUTH = "S"
WEST = "W"
EAST = "E"

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
DIR_TO_EXIT_SIDE = dict(zip(DIRECTIONS, (SOUTH, NORTH, EAST, WEST)))

SIDE_PAIRS = ((NORTH, SOUTH), (WEST, EAST), (NORTH, WEST), (NORTH, EAST), (SOUTH, WEST), (SOUTH, EAST))
OPPOSITE_SIDE = {NORTH: SOUTH, SOUTH: NORTH, EAST: WEST, WEST: EAST}
WALL = "#"

Cell = tuple[int, int]
Grid = list[str]
CrossingCosts = dict[str, int | None]


# assumption: in higher level rooms there are also only four relevant entry sides
@click.command()
@click.option("--file_name", default="example.txt")
def main(file_name: str):
    rooms = parse_rooms(CURRENT_DIRECTORY / file_name)
    costs_table = {room: compute_plain_crossing_costs(mund) for room, (_, mund) in rooms.items()}
    rec_costs_table = costs_table
    for _ in range(9):
        rec_costs_table = {
            room: compute_nested_crossing_costs(rec, rec_costs_table) for room, (rec, _) in rooms.items()
        }
    print(rec_costs_table["T"]["WE"])


def parse_rooms(file: pathlib.Path) -> dict[str, tuple[Grid, Grid]]:
    content = file.read_text().strip().split("\n\n\n")
    rooms = [c.split("\n\n") for c in content]
    return {
        name.replace('Room "', "").replace('":', ""): (rec.splitlines(), mund.splitlines()) for name, rec, mund in rooms
    }


def get_doors(grid: Grid) -> dict[str, Cell]:
    height, width = len(grid), len(grid[0])
    return {
        NORTH: (0, width // 2),
        SOUTH: (height - 1, width // 2),
        WEST: (height // 2, 0),
        EAST: (height // 2, width - 1),
    }


def get_door_sides(grid: Grid) -> dict[Cell, str]:
    return {cell: side for side, cell in get_doors(grid).items()}


def compute_plain_crossing_costs(grid: Grid) -> dict[str, int | None]:
    openings = get_doors(grid)
    return {f"{a}{b}": shortest_path_length(start=openings[a], goal=openings[b], grid=grid) for a, b in SIDE_PAIRS}


def shortest_path_length(start: Cell, goal: Cell, grid: Grid) -> int | None:
    queue = deque([(start, 0)])
    visited = set()
    while queue:
        current, cost = queue.popleft()
        if current == goal:
            return cost
        for n in get_open_neighbours(current, grid):
            if n not in visited:
                queue.append((n, cost + 1))
                visited.add(n)
    return None


def get_open_neighbours(pos: Cell, grid: Grid) -> Iterator[Cell]:
    height, width = len(grid), len(grid[0])
    i, j = pos
    for di, dj in DIRECTIONS:
        ni, nj = i + di, j + dj
        if 0 <= ni < height and 0 <= nj < width and grid[ni][nj] != WALL:
            yield ni, nj


def compute_nested_crossing_costs(grid: Grid, costs_table: dict[str, CrossingCosts]) -> CrossingCosts:
    openings = get_doors(grid)
    return {
        f"{a}{b}": get_cheapest_nested_crossing(start=openings[a], goal=openings[b], grid=grid, costs_table=costs_table)
        for a, b in SIDE_PAIRS
    }


def get_cheapest_nested_crossing(
    start: Cell, goal: Cell, grid: Grid, costs_table: dict[str, CrossingCosts]
) -> int | None:
    door_sides = get_door_sides(grid)
    queue = [(0, door_sides[start], start)]
    best = {start: 0}

    while queue:
        cost, entry_side, current = heapq.heappop(queue)
        i, j = current
        if current == goal:
            goal_side = door_sides[goal]
            room_crossings = costs_table[grid[i][j]]
            return cost + (room_crossings.get(entry_side + goal_side) or room_crossings.get(goal_side + entry_side))
        if cost > best.get(current, cost):
            continue
        for ni, nj, n_entry_side, crossing_cost in get_neighbours_in_recursive(current, entry_side, grid, costs_table):
            n_cost = cost + crossing_cost + 1
            n = (ni, nj)
            if n not in best or n_cost < best[n]:
                best[n] = n_cost
                heapq.heappush(queue, (n_cost, n_entry_side, n))
    return None


def get_neighbours_in_recursive(
    cell: Cell, entry_side: str, grid: Grid, costs_table: dict[str, CrossingCosts]
) -> Iterator[tuple[int, int, str, int]]:
    height, width = len(grid), len(grid[0])
    i, j = cell
    for d in DIRECTIONS:
        exit_side = DIR_TO_EXIT_SIDE[d]
        if exit_side == entry_side:
            continue
        ni, nj = i + d[0], j + d[1]
        crossings = get_crossings_from_side(entry_side, costs_table[grid[i][j]])
        if not any(exit_side in crossing for crossing in crossings):
            continue
        if (
            0 <= ni < height
            and 0 <= nj < width
            and len(get_crossings_from_side(OPPOSITE_SIDE[exit_side], costs_table[grid[ni][nj]])) > 0
        ):
            yield (
                ni,
                nj,
                OPPOSITE_SIDE[exit_side],
                crossings.get(entry_side + exit_side) or crossings.get(exit_side + entry_side),
            )


def get_crossings_from_side(side: str, costs: CrossingCosts) -> dict[str, int]:
    return {crossing: cost for crossing, cost in costs.items() if side in crossing and cost is not None}
