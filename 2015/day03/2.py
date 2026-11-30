import sys
import time

NORTH = "^"
SOUTH = "v"
EAST = ">"
WEST = "<"
X = 0
Y = 1
SANTA = 0
ROBO = 1

def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    instructions = content

    coords_visited: set[tuple[int, int, int]] = set()
    coord_santa = (0, 0) # x, y
    coord_robo = (0, 0)

    presents_received = 1

    coords_visited.add(coord_santa)

    turn = SANTA

    for ins in instructions:
        new_coord: tuple[int, int, int] | None = None
        prev_coord = coord_santa if turn == SANTA else coord_robo

        match ins:
            case "^":
                new_coord = (prev_coord[X], prev_coord[Y] + 1)
            case "v":
                new_coord = (prev_coord[X], prev_coord[Y] - 1)
            case ">":
                new_coord = (prev_coord[X] + 1, prev_coord[Y])
            case "<":
                new_coord = (prev_coord[X] - 1, prev_coord[Y])
            case _:
                raise Exception(f"Invalid instruction: {ins}")

        if not (new_coord in coords_visited):
            presents_received += 1

        coords_visited.add(new_coord)
        if turn == SANTA:
            coord_santa = new_coord
        else:
            coord_robo = new_coord

        turn = ROBO if turn == SANTA else SANTA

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
