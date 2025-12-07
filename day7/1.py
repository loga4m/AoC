import os
import time


def solve():
    filename: str = input("Filename: ")
    content: str = get_content(filename)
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
                if row == 4:
                    print("HI!")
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
                    print_grid(content)
                    if content[row + 1][col] == '^':
                        splits += 1
                        left: int = col - 1
                        right: int = col + 1
                        if left >= 0:
                            content[row + 1][left] = '|'
                        if right < cols:
                            content[row + 1][right] = '|'
        print_grid(content)
    print(splits)


def print_grid(content):
    os.system("clear")
    for cnt in content:
        print(''.join(cnt))
    time.sleep(0.1)


def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()
