const WILDCARD = "?";

export function determineShortestInstruction(code: string): number {
    const maxLength = code.length;
    for (let length = 1; length <= maxLength; length++) {
        const groups: Set<string>[] = [];
        for (let i = 0; i < length; i++) {
            groups.push(new Set<string>());
        }

        let isInstructionFound = true;
        for (let i = 0; i < maxLength; i++) {
            if (code[i] !== WILDCARD) {
                groups[i % length].add(code[i]);
                if (groups[i % length].size > 1) {
                    isInstructionFound = false;
                    break;
                }
            }
        }
        if (isInstructionFound) return length;
    }
    return maxLength;
}
