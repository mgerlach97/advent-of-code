import { describe, it, expect } from "vitest";
import { identifyIds } from "./solution01.js";

describe("indentifyIds", () => {
    const ids = [10, 10, 10, 10, 10, 20, 20, 20, 30, 30, 40];
    it("returns the product of the three most common IDs", () => {
        expect(identifyIds(ids, true)).toBe(10 * 20 * 30);
    });
    it("returns the product of the three least common IDs", () => {
        expect(identifyIds(ids, false)).toBe(40 * 30 * 20);
    });
    it("throws if fewer than three unique IDs exist", () => {
        expect(() => identifyIds([1, 1, 2, 2], true)).toThrow("Expected at least three unique IDs");
    });
});
