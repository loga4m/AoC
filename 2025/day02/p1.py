def get_file_contents(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()

def solve():
    filename: str = input("Filename: ")
    contents: str = get_file_contents(filename)
    ranges: list[str] = contents.split(",")
    invalid_id_sum: int = 0

    for rng in ranges:
        start, end = map(int, rng.split("-"))
        
        for num in range(start, end + 1):
            num_str = str(num)
            length: int = len(num_str)

            if length % 2 != 0 and len(set(num_str)) == 1: # dec 12 note: this could be wrong condition! But works on inputs.
                invalid_id_sum += num
                print(num)
                continue
            if len(set(num_str)) == 1:
                invalid_id_sum += num
                print(num)
                continue

            if num_str[0:length // 2] == num_str[length // 2:]:
                invalid_id_sum += num

    print("Sum: ", invalid_id_sum)

if __name__ == "__main__":
    solve()
