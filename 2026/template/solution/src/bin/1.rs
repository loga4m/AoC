use std::io;
use std::{env, fs};

const EXAMPLE: &'static str = "";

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
    //**** Raw content
    //** From file
    // let content = Parser::content_from_file().unwrap();
    //** From example
    // let content = EXAMPLE.to_string();

    //**** Content split by lines
    //** From file
    // let content: Vec<String> = Parser::content_from_file()
    //     .unwrap()
    //     .trim()
    //     .split_terminator("\n")
    //     .map(|str| str.to_string())
    //     .collect();
    //** From example
    // let content: Vec<String> = EXAMPLE
    //     .to_string()
    //     .trim()
    //     .split_terminator("\n")
    //     .map(|str| str.to_string())
    //     .collect();
}
