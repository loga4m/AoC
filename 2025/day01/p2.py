def solve() -> None:
    filename: str = input("Filename: ")
    current_num: int = 50
    pwd: int = 0

    with open(filename, "r") as src:
        for line in src:

            line = line.strip()
            if len(line) < 2:
                continue

            additive: int = 1
            clicks: int = int(line[1:])

            if line[0] == 'L':
                additive = -1

            for _ in range(clicks):
                current_num += additive
                current_num %= 100

                if current_num == 0:
                    pwd += 1

    print("Password: ", pwd)

if __name__ == "__main__":
    solve()

"""
- Idea:
    - Just brute force simulate the behavior.
      On each operation, normalize the number and check
      if we got 0.
"""
