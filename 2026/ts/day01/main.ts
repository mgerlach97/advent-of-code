import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { identifyIds } from "./solution01.js";

const currentDir = dirname(fileURLToPath(import.meta.url));

function setupInput(fileName: string): number[] {
  return readFileSync(join(currentDir, fileName), "utf8")
    .trim()
    .split(/\r?\n/)
    .map(Number);
}
function runPart(fileName: string, descending: boolean): void {
  console.log(identifyIds(setupInput(fileName), descending));
}

function part01(fileName: string): void {
  runPart(fileName, true);
}

function part02(fileName: string): void {
  runPart(fileName, false);
}

part01("example.txt");
part02("example.txt");
