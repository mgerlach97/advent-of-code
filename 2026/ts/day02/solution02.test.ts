import { describe, expect, it } from "vitest";
import { calculateDistance } from "./solution02.js";

describe("calculateDistance", () => {
    it.each([
        { ci: 0, di: 0, dist: 6 },
        { ci: 0, di: 1, dist: 1 },
        { ci: 1, di: 0, dist: 5 },
        { ci: 5, di: 0, dist: 1 },
        { ci: 2, di: 5, dist: 3 },
        { ci: 5, di: 2, dist: 3 },
    ])("calculateDistance($ci, $di) = $dist", ({ ci, di, dist }) => {
        expect(calculateDistance(ci, di)).toBe(dist);
    });
});
