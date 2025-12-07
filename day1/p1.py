def solve() -> None:
    filename: str = input("Filename: ")
    current_num: int = 50
    pwd: int = 0

    with open(filename, "r") as src:
        for line in src:

            line = line.strip()
            if len(line) < 2:
                continue

            if line[0] == 'L':
                current_num -= int(line[1:])
            else:
                current_num += int(line[1:])

            current_num %= 100 # normalize to [0, 99] range (from observations)
            if current_num == 0:
                pwd += 1

    print("Password: ", pwd)

if __name__ == "__main__":
    solve()
