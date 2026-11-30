import sys
import time

NORTH = "^"
SOUTH = "v"
EAST = ">"
WEST = "<"
X = 0
Y = 1

def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    instructions = content

    coords_visited: set[tuple[int, int, int]] = set()
    coord = (0, 0) # x, y
    presents_received = 1
    coords_visited.add(coord)

    for ins in instructions:
        new_coord: tuple[int, int, int] | None = None

        match ins:
            case "^":
                new_coord = (coord[X], coord[Y] + 1)
            case "v":
                new_coord = (coord[X], coord[Y] - 1)
            case ">":
                new_coord = (coord[X] + 1, coord[Y])
            case "<":
                new_coord = (coord[X] - 1, coord[Y])
            case _:
                raise Exception(f"Invalid instruction: {ins}")

        if not (new_coord in coords_visited):
            presents_received += 1


        coords_visited.add(new_coord)
        coord = new_coord

    print(f"{presents_received=}")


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
