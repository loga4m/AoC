import sys
import time
import hashlib


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()

    hasher = hashlib.md5()
    base = content

    i = 1

    while True:
        key = base + str(i)
        h = str(hashlib.md5(key.encode()).hexdigest())
        if h.startswith("000000"):
            break
        i += 1
    print(i)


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
