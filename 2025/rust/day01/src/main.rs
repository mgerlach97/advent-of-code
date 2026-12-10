use clap::Parser;

mod part01;
mod part02;

#[derive(Parser)]
struct Args {
    #[arg(short, long, value_parser = clap::value_parser!(u8).range(1..=2))]
    part: Option<u8>,
}

fn main() {
    let args = Args::parse();
    match args.part {
        Some(1) => part01::run(),
        Some(2) => part02::run(),
        _ => {
            println!("There is only part01 and part02");
        }
    }
}
