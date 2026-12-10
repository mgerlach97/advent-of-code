use core::panic;
use std::fs;

pub fn run() {
    let password = calculate_password(setup_input());
    println!("The password is: {password}");
}

fn setup_input() -> Vec<String> {
    let file_path = std::env::current_dir().unwrap().join("day01/input.txt");
    let contents = fs::read_to_string(file_path).expect("Something went wrong reading the file");
    contents.lines().map(|l| l.to_string()).collect()
}

fn calculate_password(input: Vec<String>) -> i32 {
    let mut password = 0;
    let mut dial = 50;
    for operation in input {
        let direction = &operation[0..1];
        match direction {
            "L" => dial -= operation[1..].parse::<i32>().unwrap(),
            "R" => dial += operation[1..].parse::<i32>().unwrap(),
            _ => panic!("Invalid direction"),
        }
        dial %= 100;
        if dial == 0 {
            password += 1;
        }
    }
    password
}
