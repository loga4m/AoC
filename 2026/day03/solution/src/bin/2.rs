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

            // Check every possible unrotated square
            for side_size in 2..=square_side_max_size {
                // Sides
                // tr -- top right
                // tl -- top left
                // br -- bottom right
                // bl -- bottom left
                let tl = grid[row].as_bytes()[col] as char;
                let tr = grid[row].as_bytes()[col + side_size - 1] as char;
                let bl = grid[row + side_size - 1].as_bytes()[col] as char;
                let br = grid[row + side_size - 1].as_bytes()[col + side_size - 1] as char;

                if tr == '#' && tr == tl && tr == br && tr == bl {
                    count += 1;
                }
            }

            // Total side size to partition: (height + width).
            //
            // Comment on the solution:
            //      I do know this is a very bad solution.
            //      What could have optimized this is to
            //      try to find the bounds to prevent
            //      checking coordinates that are
            //      off the grid.
            for side_size in 0..=(height + width) {
                // Now check rotated squares
                // Observation: given total size t, we
                // partition it to first (t - 1, 1)
                // with tl edge having coordinate
                // (cur_row - 1, cur_col + t - 1).
                // Then we check all possible
                // variations of paritioning size t
                // into two integers.

                let tl = grid[row].as_bytes()[col] as char;

                let row = row as isize;
                let col = col as isize;
                let side_size = side_size as isize;

                for i in 1..=(side_size - 1) {
                    let part1 = side_size - i;
                    let part2 = i;

                    let tr_coord = (row + part2, col + part1);
                    let br_coord = (row + side_size, col + part1 - part2);
                    let bl_coord = (row + part1, col - part2);

                    if !is_coord_within_bounds(height, width, &tr_coord)
                        || !is_coord_within_bounds(height, width, &br_coord)
                        || !is_coord_within_bounds(height, width, &bl_coord)
                    {
                        continue;
                    }

                    let tr = grid[tr_coord.0 as usize].as_bytes()[tr_coord.1 as usize] as char;
                    let br = grid[br_coord.0 as usize].as_bytes()[br_coord.1 as usize] as char;
                    let bl = grid[bl_coord.0 as usize].as_bytes()[bl_coord.1 as usize] as char;

                    if tl == '#' && tl == tr && tl == br && tl == bl {
                        count += 1;
                    }
                }
            }
        }
    }

    return count;
}

fn is_coord_within_bounds(height: usize, width: usize, coord: &(isize, isize)) -> bool {
    let y = coord.0;
    let x = coord.1;
    return (y >= 0 && y < (height as isize)) && (x >= 0 && x < (width as isize));
}
