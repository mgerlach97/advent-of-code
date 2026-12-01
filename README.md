# Advent of Code

My solutions to Advent of Code organized by year, programming language and day.

# Repository Structure

```text
.
└── 2026/
    ├── python/
    │   ├── day01/
    │   ├── day02/
    │   ├── .../
    │   ├── pyproject.toml
    │   └── uv.lock
    ├── rust/
    └── .../
```

Each year has its own directory. Within a year solutions are grouped by programming language. Each language directory contains a seperate folder for every puzzle day.

# Running Solutions

Navigate to the appropriate year and language directory to run a solution.

## Python

Python solutions use `uv` for dependency and environment management, e.g.
```bash
cd 2026/python

uv run day01 part01
```
