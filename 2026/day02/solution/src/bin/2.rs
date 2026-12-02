use std::collections::{HashMap, HashSet};
use std::io;
use std::{env, fs};

const ROAD_PATTERN_LEN: i32 = 6;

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

/// Road of waypoints has this pattern: roygbv...
#[derive(Clone, Debug)]
enum Waypoint {
    Red,
    Orange,
    Yellow,
    Green,
    Blue,
    Violet,
}

impl Waypoint {
    fn get_position_on_road_single_part(&self) -> i32 {
        match self {
            Self::Red => 0,
            Self::Orange => 1,
            Self::Yellow => 2,
            Self::Green => 3,
            Self::Blue => 4,
            Self::Violet => 5,
        }
    }

    fn calculate_distance(&self, next_waypoint: &Waypoint) -> u32 {
        let cur_wp_pos = self.get_position_on_road_single_part();
        let next_wp_pos = next_waypoint.get_position_on_road_single_part();
        let diff = next_wp_pos - cur_wp_pos;

        if diff == 0 {
            return ROAD_PATTERN_LEN as u32;
        } else if diff > 0 {
            return diff as u32;
        } else {
            return (ROAD_PATTERN_LEN - 1 - cur_wp_pos + next_wp_pos + 1) as u32;
        }
    }

    fn next_wp_ranking(&self) -> Vec<(Self, u32)> {
        let variants = Waypoint::get_variants();
        let mut ranking: Vec<(Waypoint, u32)> = Vec::with_capacity(variants.len());

        for variant in &variants {
            ranking.push(((*variant).clone(), self.calculate_distance(&variant)));
        }

        ranking.sort_by(|wp1, wp2| wp2.1.cmp(&wp1.1));

        ranking
    }

    fn to_instruction(&self) -> char {
        match self {
            Self::Red => 'r',
            Self::Yellow => 'y',
            Self::Green => 'g',
            Self::Blue => 'b',
            Self::Violet => 'v',
            Self::Orange => 'o',
        }
    }
}

impl Waypoint {
    fn get_variants() -> Vec<Self> {
        vec![
            Self::Red,
            Self::Orange,
            Self::Green,
            Self::Yellow,
            Self::Blue,
            Self::Violet,
        ]
    }
}

fn main() {
    let content = Parser::content_from_file().unwrap();
    let content = content.trim();

    let mut inst_freq_map: HashMap<char, u32> = HashMap::new();
    let mut remaining_unique_instructions: HashSet<char> = HashSet::new();

    for instruction in content.chars() {
        remaining_unique_instructions.insert(instruction);
        *inst_freq_map.entry(instruction).or_insert(0) += 1;
    }

    let mut cur_wp = Waypoint::Red;
    let mut total_distance: u32 = 0;

    while !(remaining_unique_instructions.is_empty()) {
        let ranking = cur_wp.next_wp_ranking();
        let prev_total_distance = total_distance;

        for rank in &ranking {
            let (wp, distance) = rank;
            let instruction: char = wp.to_instruction();

            if inst_freq_map
                .get(&instruction)
                .is_some_and(|freq| *freq > 0)
            {
                total_distance += distance;
                *inst_freq_map.get_mut(&instruction).unwrap() -= 1;
                if (*inst_freq_map.get(&instruction).unwrap()) == 0 {
                    remaining_unique_instructions.remove(&instruction);
                }
                cur_wp = wp.clone();
                break;
            }
        }

        if prev_total_distance == total_distance {
            panic!("Somehow ran out of instructions!");
        }
    }

    println!("{total_distance}");
}
