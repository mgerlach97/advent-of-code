import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { determineShortestInstruction } from "./solution04.js";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));

function setupInputPart01(file: string): string[] {
    return readFileSync(file, "utf-8").trim().split("\n");
}

function setupInputPart02(file: string): string {
    return setupInputPart01(file).join("");
}

function part01(file: string): number {
    const codes = setupInputPart01(file);
    let result = 0;
    for (const code of codes) {
        result += determineShortestInstruction(code);
    }
    return result;
}

function part02(file: string): number {
    const code = setupInputPart02(file);
    return determineShortestInstruction(code);
}

console.log(part01(`${CURRENT_DIRECTORY}/input.txt`));
console.log(part02(`${CURRENT_DIRECTORY}/input.txt`));
