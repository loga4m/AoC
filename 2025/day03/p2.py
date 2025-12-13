def solve():
    filename: str = input("Filename: ")
    content: list[str] | str = get_content(filename)
    content = content.split("\n")

    jolt_sum: int = 0

    for cnt in content:
        cnt = cnt.strip()
        if len(cnt) == 0:
            continue

        max_str = ""
        last_index = -1

        for i in range(12, 0, -1):
            border_idx = len(cnt) - i + 1
            if last_index == -1:
                print("Area: ", cnt[:border_idx])
            else:
                print("Area: ", cnt[last_index + 1:border_idx])

            slice = ""
            if last_index == -1:
                slice = cnt[:border_idx]
            else:
                slice = cnt[last_index + 1:border_idx]


            max_j = max(map(int, list(slice)))
            last_index += 1+slice.index(str(max_j))
        
            max_str += str(max_j)

        print(cnt)
        print("Max: ", str(max_str))
        jolt_sum += int(max_str) 

    print("Total: ", jolt_sum)



def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()

if __name__ == "__main__":
    solve()


"""
Idea:
    - In each iteration of choice, we are left with
      some territory to choose our next max number.
      The i-th choice requires there to be at least
      12 - i remaining elements on the left.
      So we have the area of [:12-i].

      On the other hand, we also need to restrict
      our area from left too based on past choice.
      If the last index was j, then our area is 
      [l + 1 : 12 - i]
      (inclusive).
"""
