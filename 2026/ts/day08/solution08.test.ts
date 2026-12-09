import { describe, expect, it } from "vitest";
import { get_char } from "./solution08.js";

describe("get_char", () => {
    it.each([
        [0, "a"],
        [1, "b"],
        [2, "c"],
        [3, "a"],
        [4, "c"],
        [5, "b"],
        [6, "c"],
        [7, "a"],
        [8, "c"],
        [9, "c"],
        [10, "b"],
        [11, "c"],
    ])("get_char('abc', %j) = %s", (target: number, expected: string) => {
        expect(get_char("abc", target)).toBe(expected);
    });
});
