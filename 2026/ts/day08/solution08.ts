export function get_char(seed: string, target: number): string {
    const length = seed.length;
    while (target >= length) {
        const step = Math.ceil((-1 + Math.sqrt(1 + 8 * (target + 1 - length))) / 2);
        const start = Math.floor(length + ((step - 1) * step) / 2);
        target = 2 * (step - 1) - (target - start);
    }
    return seed[target];
}
