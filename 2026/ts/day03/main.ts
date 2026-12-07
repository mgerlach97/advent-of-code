import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { countRotatedSquares, countSquares } from "./solution03.js";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));

function setupInput(file: string): string[] {
    return readFileSync(file, "utf-8").trim().split("\n");
}

function part01(file: string) {
    return countSquares(setupInput(file));
}

function part02(file: string) {
    return countRotatedSquares(setupInput(file));
}

console.log(part01(`${CURRENT_DIRECTORY}/input.txt`));
console.log(part02(`${CURRENT_DIRECTORY}/input.txt`));
