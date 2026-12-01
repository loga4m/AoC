use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap, HashSet};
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
    let content: Vec<u32> = Parser::content_from_file()
        .unwrap()
        .trim()
        .split_terminator("\n")
        .map(|str| str.trim().parse::<u32>().unwrap())
        .collect();

    let mut freq_map: HashMap<u32, u32> = HashMap::new();

    for num in content {
        if freq_map.contains_key(&num) {
            *freq_map.get_mut(&num).unwrap() += 1;
        } else {
            freq_map.insert(num, 0);
        }
    }

    let mut heap: BinaryHeap<Reverse<u32>> = BinaryHeap::new();

    for freq in freq_map.values() {
        heap.push(Reverse(freq.clone()));
    }

    let mut least_freqs: HashSet<u32> = HashSet::new();
    let mut result: u64 = 1;

    for _ in 0..3 {
        least_freqs.insert(heap.pop().unwrap().0);
    }

    for (num, freq) in freq_map {
        if least_freqs.contains(&freq) {
            result *= num as u64;
        }
    }

    println!("{result}");
}
