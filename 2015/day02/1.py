import sys
import time
from functools import reduce
import operator


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    box_info: list[tuple[int, int, int]] = [
        tuple(map(int, dim.split("x"))) for dim in content
    ]

    total: int = 0
    for box in box_info:
        total += surface_area(box)
        total += reduce(operator.mul, sorted(box)[:2])

    print(f"{total=}")


def surface_area(box: tuple[int, int, int]) -> int:
    surfaces: list[int] = [
        box[0] * box[1],
        box[1] * box[2],
        box[0] * box[2]
    ]
    return 2 * sum(surfaces) 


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
    start = time.perf_counter()
    solve(file_path)
    end = time.perf_counter()
    print(f"Took {end - start} seconds.")
