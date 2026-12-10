use std::{fs, path::Path};

pub fn run() {
    let file_path = Path::new("day02/input.txt");
    let contents = fs::read_to_string(file_path).expect("Should have been read.");
    let password: i64 = contents
        .trim_end()
        .split(",")
        .map(|range| {
            let (start, end) = range.split_once("-").expect("range needs a '-'");
            start.parse::<i64>().unwrap()..=end.parse::<i64>().unwrap()
        })
        .flat_map(|range| range.filter(|&id| is_invalid_id(id)))
        .sum();
    println!("The password is {password}");
}

fn is_invalid_id(id: i64) -> bool {
    let s = id.to_string();
    let b = s.as_bytes();
    (1..=b.len() / 2)
        .filter(|size| b.len().is_multiple_of(*size))
        .any(|size| b.chunks(size).all(|c| c == &b[..size]))
}
