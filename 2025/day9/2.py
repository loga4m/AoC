import sys
from collections import defaultdict
import time


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    points: list[tuple[int, int]] = [
        tuple(map(int, cnt.split(",")))
        for cnt in content
    ]

    rows = defaultdict(list)
    cols = defaultdict(list)
    row_ranges = {}

    for pt in points:
        rows[pt[1]].append(pt[0])
        rows[pt[1]].sort()
        cols[pt[0]].append(pt[1])
        cols[pt[0]].sort()

    bordered_points: list[tuple[int, int]] = points + list(generate_borders(rows, cols))
    bordered_grid_rows = defaultdict(list)

    for pt in bordered_points:
        bordered_grid_rows[pt[1]].append(pt[0])

    for y, row in bordered_grid_rows.items():
        row_ranges[y] = min(row), max(row) + 1

    max_area: int = -1

    for i in range(len(points) - 1):
        for j in range(len(points)):
            pi: tuple[int, int] = points[i]
            pj: tuple[int, int] = points[j]
            
            if pi[0] != pj[0] and pi[1] != pj[1]:
                pix, pjx = pi[0], pj[0]
                piy, pjy = pi[1], pj[1]

                min_x, max_x = min(pix, pjx), max(pix, pjx)
                min_y, max_y = min(piy, pjy), max(piy, pjy)

                horizontal_edge = (min_x, max_x + 1)
                vert_edge = (min_y, max_y + 1)

                top = row_ranges[min_y]
                bottom = row_ranges[max_y]

                covered = True

                if horizontal_edge[0] < top[0] or horizontal_edge[1] > top[1]:
                    covered = False
                if horizontal_edge[0] < bottom[0] or horizontal_edge[1] > bottom[1]:
                    covered = False

                if not covered:
                    continue

                for z in range(*vert_edge):
                    range_ = row_ranges[z]
                    if not (min_x >= range_[0] and min_x <= range_[1]):
                        covered = False
                        break
                    if not (max_x >= range_[0] and max_x <= range_[1]):
                        covered = False
                        break

                if not covered:
                    continue

            area: int = (abs(pi[0] - pj[0]) + 1) * (abs(pi[1] - pj[1]) + 1)
            max_area = max(max_area, area)

    print("Max area: ", max_area)


def generate_borders(rows, cols) -> set[tuple[int, int]]:
    green_tiles: set[tuple[int, int]] = set()

    for y, row in rows.items():
        for i in range(row[0] + 1, row[-1]):
            green_tiles.add((i, y))

    for x, col in cols.items():
        for i in range(col[0] + 1, col[-1]):
            green_tiles.add((x, i))

    return green_tiles


def generate_grid(points: list[tuple[int, int]]) -> list[list[str]]:
    points_x_sort = sorted(points, key=lambda p: p[0], reverse=True)
    points_y_sort = sorted(points, key=lambda p: p[1], reverse=True)

    cols = points_x_sort[0][0] + 1
    rows = points_y_sort[0][1] + 1

    grid: list[list[str]] = [['.'] * cols for i in range(rows)]
    for p in points:
        grid[p[1]][p[0]] = '#'
    return grid


def print_grid(grid: list[list[str]]) -> None:
    for row in grid:
        print("".join(row))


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


"""
Idea:

    - "Waiting nightmare..."
      We first generate the bordered region.
      Then, as reddit/adventofcode visualizations show, we can
      check if all points at four edges of a possible rectangle
      lie in the region by checking if they fall in the precomputed
      x value range for corresponding y.
"""
