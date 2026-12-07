const TREE = "#";

export function countSquares(area: string[]): number {
    let count = 0;
    for (let i = 0; i < area.length; i++) {
        for (let j = 0; j < area[i].length; j++) {
            if (area[i][j] !== TREE) continue;

            for (let d = 1; d < Math.min(area.length - i, area[i].length - j); d++) {
                if (area[i + d][j + d] === TREE && area[i][j + d] === TREE && area[i + d][j] === TREE) {
                    count++;
                }
            }
        }
    }
    return count;
}

export function countRotatedSquares(area: string[]): number {
    const height = area.length;
    const width = area[0].length;
    let count = countSquares(area);
    for (let i = 0; i < height; i++) {
        for (let j = 0; j < width; j++) {
            if (area[i][j] !== TREE) continue;

            for (let ii = i + 1; ii < height; ii++) {
                for (let jj = j + 1; jj < width; jj++) {
                    if (area[ii][jj] !== TREE) continue;

                    const di = ii - i;
                    const dj = jj - j;

                    const corners = [
                        [i + di + dj, j + dj - di],
                        [i + dj, j - di],
                    ];
                    if (
                        corners.every(
                            ([c1, c2]) => 0 <= c1 && c1 < height && 0 <= c2 && c2 < width && area[c1][c2] === TREE,
                        )
                    ) {
                        count++;
                    }
                }
            }
        }
    }
    return count;
}
