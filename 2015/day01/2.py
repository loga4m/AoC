import sys
import time


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    floor: int = 0
    for i in range(len(content)):
        if content[i] == '(':
            floor += 1
        else:
            floor -= 1
        if floor == -1:
            print(f"At position={i + 1}")
            break

    print(f"Ends on {floor=}")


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
