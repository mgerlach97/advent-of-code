import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { calculate, findAllPossibleValues, product } from "./solution05.js";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));

function setupInput(file: string): string[] {
    return readFileSync(file, "utf-8").trim().split(" ");
}

function part01(file: string): number {
    const buttons = setupInput(file);
    const set = new Set<number>();
    for (let i = 1; i < 4; i++) {
        for (const combo of product(buttons, i)) {
            set.add(calculate(combo));
        }
    }
    let result = 0;
    for (const s of set) {
        result += s;
    }
    return result;
}

function part02(file: string): number {
    const buttons = setupInput(file);
    const allPossibleValues = findAllPossibleValues(buttons);
    let result = 0;
    for (const p of allPossibleValues) {
        result += p;
    }
    return result;
}

console.log(part01(`${CURRENT_DIRECTORY}/input.txt`));
console.log(part02(`${CURRENT_DIRECTORY}/input.txt`));
