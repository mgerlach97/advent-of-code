export function identifyIds(ids: number[], descending: boolean): number {
    const counts = new Map<number, number>();
    for (const id of ids) {
        counts.set(id, (counts.get(id) ?? 0) + 1);
    }
    const sorted = [...counts.entries()].sort((a, b) => (a[1] - b[1]) * (descending ? -1 : 1));
    if (sorted.length < 3) {
        throw new Error("Expected at least three unique IDs");
    }
    return sorted[0][0] * sorted[1][0] * sorted[2][0];
}
