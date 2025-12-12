import sys
import time
from pprint import pp
from rectpack import newPacker
import rectpack.packer as rpacker


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    presents: list[list[list[int]]] = []
    data_groups: list[list[str]] = [[]]

    group_idx: int = 0
    for i in range(len(content)):
        if content[i] == '':
            group_idx += 1
            data_groups.append([])
            continue

        data_groups[group_idx].append(content[i])

    presents = [to_boolean(group[1:]) for group in data_groups[:-1]]
    placements: list[list[int]] = []

    for group in data_groups[-1]:
        geometry, *str_idxs = group.split()
        placements.append(
            list(map(int, geometry.strip(":").split("x"))) +
            list(map(int, str_idxs))
        )


    can_fits: int = 0

    for placement in placements:
        can_fits += int(can_fit(presents, placement))

    print("Fits: ", can_fits)


def calculate_area(present: list[list[int]]) -> int:
    area: int = 0
    for row in present:
        area += row.count(1)
    return area


def calculate_rect_area(present: list[list[int]]) -> int:
    width, height = len(present[0]), len(present)
    return width * height


def get_geometry(matrix: list[list[int]]) -> tuple[int, int]:
    return (len(matrix[0]), len(matrix)) # width, height


def can_fit(
    presents: list[list[list[int]]],
    placement: list[int],
) -> bool:
    # Definitely possible (say, we have rectangles, if they fit, def. possible)
    # Definitely impossible (add the areas: if large, def. impossible)
    # Redditers say there are no undetermined placements
    width, height = placement[:2]
    multiplicities: list[int] = placement[2:]

    rects: list[tuple[int, int]] = []

    for i in range(len(multiplicities)):
        for j in range(multiplicities[i]):
            rects.append(get_geometry(presents[i]))

    return can_rect_pack((width, height), rects)


def can_rect_pack(
    bin: tuple[int, int],
    rects: list[tuple[int, int]]
) -> bool:
    packer = newPacker(rotation=True)
    packer.add_bin(*bin)
    for rect in rects:
        packer.add_rect(*rect)
    packer.pack()
    return len(packer.rect_list()) == len(rects)


def to_boolean(present: list[str]) -> list[list[int]]:
    present_bool: list[list[int]] = []

    for row in present:
        row_bool: list[int] = [
            1 if char == '#' else 0 for char in row
        ]
        present_bool.append(row_bool)

    return present_bool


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
