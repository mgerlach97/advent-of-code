use std::{fs, path::Path};

const JOLT_LENGTH: usize = 12;

pub fn run() {
    let file_path = Path::new("day03/input.txt");
    let contents = fs::read_to_string(file_path).unwrap();
    let trimmed_contents = contents.trim_end();
    let password = get_password(trimmed_contents);
    println!("The password is {password}");
}

fn get_password(banks: &str) -> u64 {
    let mut password: u64 = 0;
    for bank in banks.lines() {
        password += get_max_jolt(bank);
    }
    password
}

fn get_max_jolt(bank: &str) -> u64 {
    let digits: Vec<u32> = bank.chars().map(|c| c.to_digit(10).unwrap()).collect();
    let mut index_used_array: [usize; JOLT_LENGTH] =
        core::array::from_fn(|i| (digits.len() - JOLT_LENGTH) + i);
    for j in (0..index_used_array[0]).rev() {
        if digits[j] >= digits[index_used_array[0]] {
            index_used_array[0] = j;
        }
    }
    for i in 1..JOLT_LENGTH {
        for j in ((index_used_array[i - 1] + 1)..index_used_array[i]).rev() {
            if digits[j] >= digits[index_used_array[i]] {
                index_used_array[i] = j;
            }
        }
    }
    index_used_array
        .iter()
        .rev()
        .enumerate()
        .map(|(k, i)| digits[*i] as u64 * 10u64.pow(k as u32))
        .sum()
}
