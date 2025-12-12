import os
import sys
import time


def solve(file_path):
    content: list[str] | list[list[str]] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")
    content = [list(cnt) for cnt in content]

    rows: int = len(content)
    cols: int = len(content[0])

    splits: int = 0

    for row in range(rows - 1):
        for col in range(cols):
            if content[row][col] == 'S':
                content[row + 1][col] = '|'
                break
            if content[row][col] == '|':
                if content[row + 1][col] == '^':
                    splits += 1
                    left: int = col - 1
                    right: int = col + 1
                    if left >= 0:
                        content[row + 1][left] = '|'
                    if right < cols:
                        content[row + 1][right] = '|'
            elif content[row][col] == '.':
                if row != 0 and content[row - 1][col] == '|':
                    content[row][col] = '|'
                    if content[row + 1][col] == '^':
                        splits += 1
                        left: int = col - 1
                        right: int = col + 1
                        if left >= 0:
                            content[row + 1][left] = '|'
                        if right < cols:
                            content[row + 1][right] = '|'
    print_grid(content)
    print(f"{splits=}")


def print_grid(content):
    os.system("clear")
    for cnt in content:
        print(''.join(cnt))
    time.sleep(0.05)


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
    solve(file_path)
