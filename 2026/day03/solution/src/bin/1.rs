use std::io;
use std::{env, fs};

struct Parser;

impl Parser {
    fn parse_path(args: &[String]) -> Option<String> {
        if args.len() != 2 {
            return None;
        }
        let fpath = &args[1];
        return Some(fpath.clone());
    }
    fn content_from_file() -> io::Result<String> {
        let args: Vec<String> = env::args().collect();
        let file_path: String = Self::parse_path(&args).expect("parse file path");

        let content = fs::read_to_string(file_path).expect("Should've been able to read the file");

        return Ok(content);
    }
}

fn main() {
    let content: Vec<String> = Parser::content_from_file()
        .unwrap()
        .trim()
        .split_terminator("\n")
        .map(|str| str.to_string())
        .collect();

    assert!(!content.is_empty(), "grid must not be empty");

    println!("{}", calculate_squares(&content));
}

fn calculate_squares(grid: &[String]) -> u32 {
    let (height, width) = (grid.len(), grid.first().unwrap().len());

    let mut count: u32 = 0;

    for row in 0..height {
        let rem_height = height - row;
        for col in 0..width {
            let rem_width = width - col;

            let square_side_max_size = rem_height.min(rem_width);

            // Check every possible square
            for side_size in 2..=square_side_max_size {
                // Sides
                // tr -- top right
                // tl -- top left
                // br -- bottom right
                // bl -- bottom left
                let tr = grid[row].as_bytes()[col] as char;
                let tl = grid[row].as_bytes()[col + side_size - 1] as char;
                let br = grid[row + side_size - 1].as_bytes()[col] as char;
                let bl = grid[row + side_size - 1].as_bytes()[col + side_size - 1] as char;

                if tr == '#' && tr == tl && tr == br && tr == bl {
                    count += 1;
                }
            }
        }
    }

    return count;
}
