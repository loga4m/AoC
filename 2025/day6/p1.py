import math


def solve():
    filename: str = input("Filename: ")
    content: str = get_content(filename)
    content = content.strip()
    content = content.split()

    print(content)
    numbers: list[int] = []
    ops: list[str] = []


    for cnt in content:
        if cnt.isdigit():
            numbers.append(int(cnt))
        elif len(cnt) == 1:
            ops.append(cnt)
    print("Numbers: ", numbers)
    print(ops)

    group_size: int = len(ops)


    total: int = 0

    num_inx = 0
    for op in ops:
        nums = []
        # Get group
        for i in range(0, group_size):
            inx = num_inx + i*group_size
            if inx < len(numbers):
                nums.append(numbers[inx])
        print("Group: ", nums)
        if op == '*':
            res = 1
            for n in nums:
                res *= n
            total += res
        else:
            res = 0
            for n in nums:
                res += n
            total += res
        num_inx += 1
    print(total)

def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()
