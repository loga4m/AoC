def solve():
    filename: str = input("Filename: ")
    content: list[str] | str = get_content(filename)
    content = content.split("\n")

    jolt_sum: int = 0

    for cnt in content:
        cnt = cnt.strip()
        if len(cnt) == 0:
            continue

        max_right = max(map(int, list(cnt[:-1])))
        min_index = cnt.index(str(max_right))
        max_left = max(map(int, list(cnt[min_index + 1:])))

        print(cnt)
        print("Max: ", str(max_right) + str(max_left))
        jolt_sum += int(str(max_right) + str(max_left))

    print("Total: ", jolt_sum)


def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()

if __name__ == "__main__":
    solve()

"""
- Idea:
    - As we can observe, we need to choose the first
      digit as large as possible. We have N - 1 choices.
      Thus, we pick the max in list elements from 1 up to N - 1,
      inclusive.
      Then we can choose the next max digit from MAX_CHOSEN...N
      slice.
"""
