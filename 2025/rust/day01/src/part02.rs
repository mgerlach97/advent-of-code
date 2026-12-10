use std::fs;

pub fn run() {
    let new_password = calculate_new_password(setup_input());
    println!("The new password is: {new_password}");
}

fn setup_input() -> Vec<String> {
    let file_path = std::env::current_dir().unwrap().join("day01/input.txt");
    let contents = fs::read_to_string(file_path).expect("Something went wrong reading this file");
    contents.lines().map(|l| l.to_string()).collect()
}

fn calculate_new_password(input: Vec<String>) -> i32 {
    let mut password = 0;
    let mut dial = 50;

    for operation in input {
        let direction = &operation[0..1];
        let movement;
        print!("Dial before operation {}: {}; ", operation, dial);
        match direction {
            "L" => {
                movement = operation[1..].parse::<i32>().unwrap();
                if movement.abs() >= dial {
                    if dial == 0 {
                        password += (movement.abs() - dial) / 100;
                        println!("zeros {}", (movement.abs() - dial) / 100);
                    } else {
                        password += 1 + (movement.abs() - dial) / 100;
                        println!("zeros {}", 1 + (movement.abs() - dial) / 100);
                    }
                } else {
                    println!("zeros 0");
                }
                dial -= movement;
            }
            "R" => {
                movement = operation[1..].parse::<i32>().unwrap();
                password += (dial + movement) / 100;
                println!("zeros {}", (dial + movement) / 100);
                dial += movement;
            }
            _ => panic!("Invalid direction"),
        }
        dial = dial.rem_euclid(100);
    }
    password
}
