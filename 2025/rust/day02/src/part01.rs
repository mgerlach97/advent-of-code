use std::{fs, path::Path};

pub fn run() {
    let file_path = Path::new("day02/input.txt");
    let contents = fs::read_to_string(file_path).expect("Should have read the file.");
    let trimmed_contents = contents.trim_end();

    let parts: Vec<&str> = trimmed_contents.split(',').collect();

    let mut result = 0;
    for p in parts {
        println!("{p}");
        let elements: Vec<i64> = p.split("-").map(|s| s.parse::<i64>().unwrap()).collect();
        let first = elements[0];
        let second = elements[1];

        for i in first..second {
            let i_as_string = i.to_string();
            if i_as_string.len() % 2 == 0 {
                let first_half = &i_as_string[..i_as_string.len() / 2];
                let second_half = &i_as_string[i_as_string.len() / 2..];
                if first_half == second_half {
                    result += i;
                }
            }
        }
    }
    println!("The result is {result}");
}
