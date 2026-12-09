import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));
type Graph = Map<string, Set<string>>;

function setupInput(file: string): string[] {
    return readFileSync(file, "utf-8").trim().split("\n");
}

function getGraph(connections: string[]): Graph {
    const graph = new Map<string, Set<string>>();
    for (const connection of connections) {
        const [node, neighbours] = connection.split("-");
        for (const neighbour of neighbours.split(",")) {
            graph.set(node, graph.get(node)?.add(neighbour) ?? new Set([neighbour]));
            graph.set(neighbour, graph.get(neighbour)?.add(node) ?? new Set([node]));
        }
    }
    return graph;
}

function getDistances(start: string, graph: Graph): Map<string, number> {
    const distances = new Map<string, number>([[start, 0]]);
    let queue = [start];
    while (queue.length > 0) {
        const current = queue[0];
        queue = queue.slice(1);
        const next_distance = (distances.get(current) ?? 0) + 1;
        for (const neighbour of graph.get(current) ?? []) {
            if (!distances.has(neighbour)) {
                distances.set(neighbour, next_distance);
                queue.push(neighbour);
            }
        }
    }

    return distances;
}

function part01(fileName: string) {
    const graph = getGraph(setupInput(`${CURRENT_DIRECTORY}/${fileName}`));
    let best = Infinity;
    let center = "";
    for (const [node, _] of graph) {
        const distances = getDistances(node, graph);
        let ecc = distances.size < graph.size ? Infinity : Math.max(...distances.values());
        if (ecc < best) {
            best = ecc;
            center = node;
        }
    }
    console.log(center);
}

part01("input.txt");
