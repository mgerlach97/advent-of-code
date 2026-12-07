import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { calculateDistance, MAX_DISTANCE, ROBOT_WAYPOINTS } from "./solution02.js";

const CURRENT_DIR = dirname(fileURLToPath(import.meta.url));

function setupInput(file: string): string {
    return readFileSync(file, "utf-8").trim();
}

function part01(file: string): void {
    const program = setupInput(file);
    let currentIndex = 0;
    let distance = 0;
    for (const p of program) {
        const destinationIndex = ROBOT_WAYPOINTS.indexOf(p);
        if (destinationIndex === -1) {
            throw new Error(`Unknown waypoint: ${p}`);
        }
        distance += calculateDistance(currentIndex, destinationIndex);
        currentIndex = destinationIndex;
    }
    console.log(distance);
}

function part02(file: string): void {
    const program = new Map<string, number>();
    for (const p of setupInput(file)) {
        program.set(p, (program.get(p) ?? 0) + 1);
    }
    let distance = 0;
    let currentIndex = 0;
    while (program.size > 0) {
        for (let i = 0; i < MAX_DISTANCE; i++) {
            const destinationIndex = (currentIndex - i + MAX_DISTANCE) % MAX_DISTANCE;
            const p = ROBOT_WAYPOINTS[destinationIndex];
            const count = program.get(p) ?? 0;
            if (count > 0) {
                distance += calculateDistance(currentIndex, destinationIndex);
                currentIndex = destinationIndex;
                if (count === 1) {
                    program.delete(p);
                } else {
                    program.set(p, count - 1);
                }
                break;
            }
        }
    }
    console.log(distance);
}

part01(`${CURRENT_DIR}/input.txt`);
part02(`${CURRENT_DIR}/input.txt`);
