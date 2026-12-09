import { Matrix, SingularValueDecomposition } from "ml-matrix";
import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));

function setupInput(file: string): string[] {
    return readFileSync(file, "utf-8").trim().split("\n");
}

function part01(fileName: string): void {
    const instructions = setupInput(`${CURRENT_DIRECTORY}/${fileName}`);
    const positions = new Map<string, [number, number]>();
    let queue = [...instructions];
    while (!positions.has("SHOVEL")) {
        const current = queue[0];
        queue = queue.slice(1);
        if (current.includes("at")) {
            const [node, , , position] = current.split(/\s+/);
            positions.set(node, position.split(",").map((x) => parseInt(x, 10)) as [number, number]);
            continue;
        } else if (current.includes("+") || current.includes("-")) {
            const [node, , dist, , origin] = current.split(/\s+/);
            if (positions.has(origin)) {
                const [dx, dy] = dist.split(",").map((x) => parseInt(x, 10));
                const [x, y] = positions.get(origin)!;
                positions.set(node, [x + dx, y + dy]);
                continue;
            }
        } else if (current.includes("between")) {
            const [node, , , o1, , o2] = current.split(/\s+/);
            if (positions.has(o1) && positions.has(o2)) {
                const p1 = positions.get(o1)!;
                const p2 = positions.get(o2)!;
                positions.set(node, [Math.floor((p1[0] + p2[0]) / 2), Math.floor((p1[1] + p2[1]) / 2)]);
                continue;
            }
        }
        queue.push(current);
    }
    console.log(positions.get("SHOVEL") ?? "no shovel");
}

function part02(fileName: string): void {
    const instructions = setupInput(`${CURRENT_DIRECTORY}/${fileName}`);
    const names = new Set<string>();
    for (const instruction of instructions) {
        if (instruction.includes("at")) {
            const [node, , ,] = instruction.split(/\s+/);
            names.add(node);
        } else if (instruction.includes("from")) {
            const [node, , , , origin] = instruction.split(/\s+/);
            names.add(node);
            names.add(origin);
        } else if (instruction.includes("between")) {
            const [node, , , a, , b] = instruction.split(/\s+/);
            names.add(node);
            names.add(a);
            names.add(b);
        }
    }

    const idx = new Map([...names].map((n, i) => [n, i]));
    const n = names.size;
    const m = instructions.length;

    const A = Matrix.zeros(m, n);
    const bx = Matrix.zeros(m, 1);
    const by = Matrix.zeros(m, 1);

    for (let row = 0; row < m; row++) {
        const instruction = instructions[row];
        if (instruction.includes("at")) {
            const [node, , , pos] = instruction.split(/\s+/);
            const [x, y] = pos.split(",").map((x) => parseInt(x, 10));
            A.set(row, idx.get(node)!, 1);
            bx.set(row, 0, x);
            by.set(row, 0, y);
        } else if (instruction.includes("from")) {
            const [node, , dist, , origin] = instruction.split(/\s+/);
            const [dx, dy] = dist.split(",").map((x) => parseInt(x, 10));
            A.set(row, idx.get(node)!, 1);
            A.set(row, idx.get(origin)!, -1);
            bx.set(row, 0, dx);
            by.set(row, 0, dy);
        } else if (instruction.includes("between")) {
            const [node, , , a, , b] = instruction.split(/\s+/);
            A.set(row, idx.get(node)!, 2);
            A.set(row, idx.get(a)!, -1);
            A.set(row, idx.get(b)!, -1);
        }
    }

    const svd = new SingularValueDecomposition(A, { autoTranspose: true });
    const x = svd.solve(bx);
    const y = svd.solve(by);
    const positions = new Map([...names].map((name, i) => [name, [Math.round(x.get(i, 0)), Math.round(y.get(i, 0))]]));

    console.log(positions.get("SHOVEL"));
    console.log(positions.get("X"));
}

part01("input.txt");
part02("input.txt");
