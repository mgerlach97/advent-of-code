import math
import pathlib
from collections import defaultdict, deque

import click

_CURRENT_DIRECTORY = pathlib.Path(__file__).parent


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    graph = get_graph(_setup_input(_CURRENT_DIRECTORY / file_name))
    best = math.inf
    center = ""
    for node in graph:
        distances = get_distances(start=node, graph=graph)
        # eccentricity - maximum shortest-path distance from a node to any other node
        ecc = math.inf if len(distances) < len(graph) else max(distances.values())
        if ecc < best:
            best = ecc
            center = node
    print(center)


def _setup_input(file: pathlib.Path) -> list[str]:
    return file.read_text().strip().splitlines()


def get_graph(connections: list[str]) -> defaultdict[set]:
    graph = defaultdict(set)
    for connection in connections:
        node, neighbours = connection.split("-")
        for neighbour in neighbours.split(","):
            graph[node].add(neighbour)
            graph[neighbour].add(node)
    return graph


def get_distances(start: str, graph: dict[str, set[str]]) -> dict[str, int]:
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        next_distance = distances[current] + 1
        for neighbour in graph[current]:
            if neighbour not in distances:
                distances[neighbour] = next_distance
                queue.append(neighbour)
    return distances
