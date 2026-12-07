import { describe, expect, it } from "vitest";
import { determineShortestInstruction } from "./solution04.js";

describe("determineShortestInstruction", () => {
    it.each([
        { code: "rrrr", length: 1 },
        { code: "rgbrg", length: 3 },
        { code: "r?brg", length: 3 },
        { code: "???", length: 1 },
        { code: "", length: 0 },
    ])("determineShortestInstruction($code) = $length", ({ code, length }) => {
        expect(determineShortestInstruction(code)).toBe(length);
    });
});
