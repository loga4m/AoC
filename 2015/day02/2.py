import sys
import time
import operator
from dataclasses import dataclass
from functools import reduce


@dataclass
class Box:
    dimension: tuple[int, int, int]

    @property
    def volume(self) -> int:
        return reduce(operator.mul, self.dimension) 

    @property
    def min_perimeter(self) -> int:
        return 2 * sum(sorted(self.dimension)[:2])

    @property
    def area(self) -> int:
        return 2 * (
            self.dimension[0] * self.dimension[1] +
            self.dimension[0] * self.dimension[2] +
            self.dimension[1] * self.dimension[2]
        )


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    boxes: list[tuple[int, int, int]] = [
        Box(tuple(map(int, dim.split("x")))) for dim in content
    ]

    total: int = 0
    for box in boxes:
        total += box.min_perimeter + box.volume

    print(f"{total=}")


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
