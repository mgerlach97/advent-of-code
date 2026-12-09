import { readFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { get_char } from "./solution08.js";

const CURRENT_DIRECTORY = dirname(fileURLToPath(import.meta.url));

interface Situation {
    seed: string;
    password_start: number;
    password_length: number;
}

function setupInputPart01(file: string): Situation {
    const content = readFileSync(file, "utf-8").trim().split("\n");
    return {
        seed: content[0].split(/\s+/)[1],
        password_start: parseInt(content[1].split(/\s+/)[2], 10),
        password_length: parseInt(content[2].split(/\s+/)[2], 10),
    };
}

function part01(fileName: string): void {
    const { seed, password_start, password_length } = setupInputPart01(`${CURRENT_DIRECTORY}/${fileName}`);
    let step = 1;
    const minLength = password_start + password_length;
    let word = seed;
    while (word.length < minLength) {
        word += [...word.slice(step - 1, 2 * step - 1)].reverse().join("");
        step++;
    }
    console.log(word.slice(password_start - 1, password_start + password_length - 1));
}

function setupInputPart02(file: string): Situation {
    const { seed, password_start, password_length } = setupInputPart01(file);
    return {
        seed: seed,
        password_start: password_start + 100_000_000_000_000,
        password_length: password_length,
    };
}

function part02(fileName: string) {
    const { seed, password_start, password_length } = setupInputPart02(`${CURRENT_DIRECTORY}/${fileName}`);
    let word = "";
    for (let i = password_start - 1; i < password_start + password_length - 1; i++) {
        word += get_char(seed, i);
    }
    console.log(word);
}

part01("input.txt");
part02("input.txt");
