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
enum Waypoint {
    Red,
    Orange,
    Yellow,
    Green,
    Blue,
    Violet
}

impl Waypoint {
    fn get_position_on_road_single_part(&self) -> i32 {
        match self {
            Self::Red => 0,
            Self::Orange => 1,
            Self::Yellow => 2,
            Self::Green => 3,
            Self::Blue => 4,
            Self::Violet => 5
        }
    }

    fn calculate_distance(&self, next_waypoint: &Waypoint) -> u32 {
        let cur_wp_pos= self.get_position_on_road_single_part();
        let next_wp_pos = next_waypoint.get_position_on_road_single_part();
        let diff = next_wp_pos - cur_wp_pos;

        if diff == 0 {
            return ROAD_PATTERN_LEN as u32; 
        }
        else if diff > 0 {
            return diff as u32;
        }
        else {
            return (ROAD_PATTERN_LEN - 1 - cur_wp_pos + next_wp_pos + 1) as u32;
        }
    }
}

impl Waypoint {
    fn build(instruction: char) -> Option<Self> {
        let waypoint = 
        match instruction {
            'r' => Self::Red,
            'o' => Self::Orange,
            'y' => Self::Yellow,
            'g' => Self::Green,
            'b' => Self::Blue,
            'v' => Self::Violet,
            _ => return None
        };
        Some(waypoint)
    } 
}

fn main() {
    let content = Parser::content_from_file().unwrap();
    let content = content.trim();

    let mut cur_wp = Waypoint::Red;
    let mut total_distance: u32 = 0;

    for instruction in content.chars() {
        let next_waypoint = Waypoint::build(instruction).unwrap();
        total_distance += cur_wp.calculate_distance(&next_waypoint);
        cur_wp = next_waypoint;
    }

    println!("{total_distance}");
}
