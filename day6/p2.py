import math


def solve():
    filename: str = input("Filename: ")
    content: str = get_content(filename)
    content = content.strip()
    content = content.split("\n")

    numbers = content[:-1]
    ops = content[-1].strip().split()

    numbers_col = []
    nums_col = []

    for i in range(len(numbers[0])):
        curr = ""
        for j in range(len(numbers)):
            curr += numbers[j][i]
        if curr.strip() != '':
            nums_col.append(curr)
        else:
            numbers_col.append(nums_col)
            nums_col = []

    if nums_col:
        numbers_col.append(nums_col)

    total: int = 0

    for i in range(0, len(ops)):
        nums = numbers_col[i]
        op = ops[i]
        if op == '*':
            res = 1
            for n in nums:
                res *= int(n.strip())
            total += res
        else:
            res = 0
            for n in nums:
                res += int(n.strip())
            total += res
    print(total)


def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()

"""
Idea:
    - Parsing nightmare
      Since the input numbers are column-wise, it is guaranteed that
      each line has the same length for numbers line.

      Therefore, we can read the numbers column-wise of each operation
      right away from the start.

      The spaces matter.
      Note that each group, when read column-wise, is separated by the
      column of spaces. Thus, we can also group the column-wise numbers
      during input parsing.

      The result is a matrix with size exactly equal to the number
      of operations. So we just pick up the row corresponding to the
      operation index in `ops`.
"""
