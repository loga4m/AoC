import sys
import time
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    points: list[Point] = [
        Point(*map(int, cnt.split(",")))
        for cnt in content
    ]

    max_area: int = 0

    for i in range(len(points) - 1):
        for j in range(len(points)):
            pi: Point = points[i]
            pj: Point = points[j]
            area: int = (abs(pi.x - pj.x) + 1) * (abs(pi.y - pj.y) + 1)
            max_area = max(max_area, area)

    print("Max area: ", max_area)


def get_content(file_path: str) -> str:
    try:
        with open(file_path, "r") as src:
            return src.read()
    except FileNotFoundError:
        raise SystemExit(f"File '{file_path}' not found.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 1:
        raise SystemExit(f"Usage: {sys.argv[0]} <file_path>")
    file_path = args[0]
    start_time = time.perf_counter()
    solve(file_path)
    end_time = time.perf_counter()
    print(f"Took {end_time - start_time} seconds.")
