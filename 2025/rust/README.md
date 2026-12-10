# Advent of Code 2025 (Rust)

Solutions for Adven of Code 2025 in Rust.

The project is a `cargo` workspace with one crate per day.

## Structure

```text
rust/
├── Cargo.toml        # workspace root, shared dependencies and settings
├── Cargo.lock
├── day01/
│   ├── Cargo.toml
│   └── src/main.rs
├── day02/
└── ...
```

## Requirements
- Rust (stable), installed via rustup

## Usage
Run all commands from this directory (`2025/rust`).

```bash
# Run a day
cargo run -p day01 --release -- --part 1

# Check formatting and lints
cargo fmt --all --check
cargo clippy --workspace
```

## Adding a new day
```bash
cargo new day02
```

The workspace picks up new `dayXX` folders automatically (`members = ["day*"]`).