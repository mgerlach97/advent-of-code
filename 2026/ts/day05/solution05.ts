const MAX_VALUE = 9999;

export function calculate(buttons: string[]): number {
    let result = 0;
    for (const button of buttons) {
        result = useButton(result, button);
    }
    return result;
}

export function useButton(result: number, button: string): number {
    const normalizedButton = button.replace(/^\[|\]$/g, "");
    if (normalizedButton.startsWith("*")) {
        result *= Number(normalizedButton.slice(1));
    } else if (normalizedButton.startsWith("/")) {
        result = Math.floor(result / Number(normalizedButton.slice(1)));
    } else if (normalizedButton.includes("->")) {
        const [oldValue, newValue] = normalizedButton.split("->");
        result = Number(result.toString().replaceAll(oldValue, newValue));
    } else if (normalizedButton === "oct") {
        result = Number(result.toString(8));
    } else if (normalizedButton === "bksp") {
        result = Number(result.toString().slice(0, -1));
    } else {
        result = Number(`${result || ""}${normalizedButton}`);
    }
    return result;
}

class Deque<T> {
    private items: T[] = [];

    constructor(initialItems: T[] = []) {
        this.items = [...initialItems];
    }

    pushBack(value: T): void {
        this.items.push(value);
    }
    pushFront(value: T): void {
        this.items.unshift(value);
    }
    popBack(): T | undefined {
        return this.items.pop();
    }
    popFront(): T | undefined {
        return this.items.shift();
    }
    get length(): number {
        return this.items.length;
    }
}

export function findAllPossibleValues(buttons: string[]): Set<number> {
    let start = 0;
    const visited = new Set<number>([start]);
    const queue = new Deque<number>([start]);
    while (queue.length > 0) {
        const current = queue.popFront();
        if (current === undefined) {
            throw new Error("Queue entry is undefined.");
        }
        for (const button of buttons) {
            const nextValue = useButton(current, button);
            if (nextValue <= MAX_VALUE && !visited.has(nextValue)) {
                visited.add(nextValue);
                queue.pushBack(nextValue);
            }
        }
    }
    return visited;
}

export function* product<T>(array: readonly T[], repeat: number): Generator<T[]> {
    if (repeat === 0) {
        yield [];
        return;
    }

    for (const a of array) {
        for (const rest of product(array, repeat - 1)) {
            yield [a, ...rest];
        }
    }
}
