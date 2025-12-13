def solve():
    filename: str = input("Filename: ")
    content: list[str] | str = get_content(filename)
    content = content.strip()
    content = content.split("\n")

    COLS: int = len(content[0])
    ROWS: int = len(content)

    print(COLS, ROWS)
    count: int = 0

    for row in range(ROWS):
        for col in range(COLS):
            if content[row][col] == '.':
                continue
            local_cnt = 0

            top_row = row - 1
            prev_col = col - 1

            left = col - 1
            right = col + 1

            bottom_row = row + 1

            check_row_start_index = prev_col if prev_col >= 0 else col
            end_row_index = col + 1 if col + 1 < COLS else col

            for i in range(check_row_start_index, end_row_index + 1):
                if top_row >= 0:
                    if content[top_row][i] == '@':
                        local_cnt += 1
                if bottom_row < ROWS:
                    if content[bottom_row][i] == '@':
                        local_cnt += 1

            if left >= 0 and content[row][left] == '@':
                local_cnt += 1

            if right < COLS and content[row][right] == '@':
                local_cnt += 1

            if local_cnt < 4:
                count += 1

    print("Count: ", count)


def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()

"""
- Feels like a portion of Conway's Game of Life.
"""
