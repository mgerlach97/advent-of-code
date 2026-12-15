import dataclasses
import math
import pathlib

import click

CURRENT_DIRECTORY = pathlib.Path(__file__).parent
INITIAL_ACC = 2026
TARGET = 2026


@click.group()
def main(): ...


@main.command()
@click.option("--file_name", default="example.txt")
def part01(file_name: str):
    instructions = setup_input(CURRENT_DIRECTORY / file_name)
    acc = INITIAL_ACC
    for instruction in instructions:
        acc = instruction.evaluate(acc)
    print(acc)


@main.command()
@click.option("--file_name", default="example.txt")
def part02(file_name: str):
    instructions = setup_input(CURRENT_DIRECTORY / file_name)
    intervals: list[tuple[float, float]] = [(TARGET, TARGET + 1)]  # right open intervals
    for i in reversed(instructions):
        intervals = i.evaluate_backwards(intervals)
    print(sum(interval_size(i) for i in intervals))


def setup_input(file: pathlib.Path) -> list[Instruction]:
    instructions = []
    for i in file.read_text().strip().splitlines():
        match i.split():
            case _, _, v1, op, v2:
                instructions.append(Instruction(op=Operation(v1, v2, op)))
            case _, _, v1, op, v2, _, c1, comp, c2:
                instructions.append(Instruction(op=Operation(v1, v2, op), comp=Comparison(c1, c2, comp)))

    return instructions


@dataclasses.dataclass
class Instruction:
    op: Operation
    comp: Comparison | None = None

    def evaluate(self, acc: int) -> int:
        if self.comp and self.comp.evaluate(acc):
            return self.op.evaluate(acc)
        elif self.comp is None:
            return self.op.evaluate(acc)
        return acc

    def evaluate_backwards(self, intervals: list[tuple[float, float]]) -> list[tuple[float, float]]:
        new_intervals = []
        for interval in intervals:
            new = self.op.inverse_interval(interval)
            if self.comp is None:
                new_intervals.append(new)
            else:
                if (pre := intersection(self.comp.false_range(), interval)) is not None:
                    new_intervals.append(pre)
                if (post := intersection(self.comp.true_range(), new)) is not None:
                    new_intervals.append(post)
        return merge(new_intervals)


@dataclasses.dataclass
class Operation:
    v1: str
    v2: str
    op: str

    def evaluate(self, acc: int) -> int:
        if self.op == "-":
            return int(self.v1) - acc
        return acc + int(self.v2)

    def inverse_interval(self, interval: tuple[float, float]) -> tuple[float, float]:
        lo, hi = interval
        if self.op == "-":  # post = c - acc
            c = int(self.v1)
            return (c - hi + 1, c - lo + 1)
        # post = acc + k
        k = int(self.v2)
        return (lo - k, hi - k)


@dataclasses.dataclass
class Comparison:
    c1: str
    c2: str
    comp: str

    def evaluate(self, acc: int) -> bool:
        if self.comp == ">":
            return acc > int(self.c2)
        return acc < int(self.c2)

    def true_range(self) -> tuple[float, float]:
        t = int(self.c2)
        return (t + 1, math.inf) if self.comp == ">" else (-math.inf, t)

    def false_range(self) -> tuple[float, float]:
        t = int(self.c2)
        return (-math.inf, t + 1) if self.comp == ">" else (t, math.inf)


def intersection(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float] | None:
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo < hi else None


def merge(intervals: list[tuple[float, float]]) -> list[tuple[float, float]]:
    intervals = sorted(intervals)
    out: list[tuple[float, float]] = []
    for lo, hi in intervals:
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def interval_size(interval: tuple[float, float]) -> float:
    return interval[1] - interval[0]
