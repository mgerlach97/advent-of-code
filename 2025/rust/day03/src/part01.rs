use std::{fs, path::Path};

pub fn run() {
    let file_path = Path::new("day03/input.txt");
    let contents = fs::read_to_string(file_path).unwrap();
    let trimmed_contents = contents.trim_end();
    let password = get_password(&trimmed_contents);
    println!("The password is {password}");
}

fn get_password(banks: &&str) -> u32 {
    banks.split("\n").map(|bank| get_max_jolt(&bank)).sum()
}

fn get_max_jolt(bank: &&str) -> u32 {
    let bank_array: Vec<u32> = bank.chars().map(|c| c.to_digit(10).unwrap()).collect();
    let mut max_jolt = 0;
    for i in 0..bank.len() - 1 {
        for j in i + 1..bank.len() {
            let jolt = bank_array[i] * 10 + bank_array[j];
            if max_jolt < jolt {
                max_jolt = jolt;
            }
        }
    }
    max_jolt
}
