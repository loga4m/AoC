import sys
memo = {}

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
    s_col = None
    for i in range(cols):
        if content[0][i] == 'S':
            s_col = i
    for cnt in content:
        print(''.join(cnt))

    print(f"{splits=}")
    print("Timelines=", 1 + timeline_counter((1, s_col), content))


def timeline_counter(curr_coord, matrix):
    row, col = curr_coord
    if curr_coord in memo:
        return memo[curr_coord]
    if row + 1 == len(matrix):
        memo[curr_coord] = 0
        return 0
    if matrix[row][col] == '|':
        if matrix[row + 1][col] == '|':
            if (row + 1, col) in memo:
                return memo[(row + 1, col)]
            memo[(row + 1, col)] = timeline_counter((row + 1, col), matrix)
            return memo[(row + 1, col)]
        elif matrix[row + 1][col] == '^':
            sum_ = 1
            if col - 1 >= 0:
                if (row + 1, col -1) not in memo:
                    memo[(row + 1, col - 1)] = timeline_counter((row + 1, col - 1), matrix)
                sum_ += memo[(row + 1, col - 1)]
            if col + 1 < len(matrix[0]):
                if (row + 1, col + 1) not in memo:
                    memo[(row + 1, col + 1)] = timeline_counter((row + 1, col + 1), matrix)
                sum_ += memo[(row + 1, col + 1)]
            return sum_
    memo[curr_coord] = 0
    return 0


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


"""
Idea:
    - First, get the final matrix
    - Then, use recursive calculation of timeline. From the observation, it can be
      deduced that at each branching, we can add only one more timeline + the timeline
      count of child branches.
      Only elements with '|' are processed. Otherwise, the timeline will be 0 for
      that sub problem.

      This was actually very tricky. One may be tempted to think each branching adds
      two more timelines. But it is actually not: if we can really create two brances,
      we get one more branch. That's why the `sum_` above works the way it does.

      One may ask, what if we can't create two branches?
      Yes, in this edge case, timeline count does not change. But this case never
      occurs in the problem inputs.

      If we care about these edge cases, we can modify the code to have +1 in `sum_`
      only when there are two branches which can be created.

      Also, we must use memoization since there are overlapping paths which can
      be problematic in larges size (exponential growth).
"""
