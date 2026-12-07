import { describe, expect, it } from "vitest";
import { countRotatedSquares, countSquares } from "./solution03.js";

describe("countSquares", () => {
    it.each([
        { area: ["...", "...", "..."], squareCount: 0 },
        { area: ["#.#", ".#.", "###"], squareCount: 1 },
        { area: ["##.", "##.", "##."], squareCount: 2 },
        { area: ["###", "...", "###"], squareCount: 1 },
        { area: ["###", "###", "###"], squareCount: 5 },
    ])("countSquares($area) = $squareCount", ({ area, squareCount }) => {
        expect(countSquares(area)).toBe(squareCount);
    });
});

describe("countRotatedSquares", () => {
    it.each([
        { area: ["...", "...", "..."], squareCount: 0 },
        { area: ["#.#", ".#.", "###"], squareCount: 1 },
        { area: ["##.", "##.", "##."], squareCount: 2 },
        { area: ["###", "...", "###"], squareCount: 1 },
        { area: ["###", "###", "###"], squareCount: 6 },
    ])("countRotatedSquares($area) = $squareCount", ({ area, squareCount }) => {
        expect(countRotatedSquares(area)).toBe(squareCount);
    });
});
