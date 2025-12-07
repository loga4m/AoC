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

            if length == 1:
                continue

            if len(set(num_str)) == 1:
                invalid_id_sum += num
                print(num)
                continue

            group_size = 2

            while group_size < length:

                if length % group_size == 0:
                    first_group: str = num_str[0:group_size]
                    all_equal: bool = True

                    for i in range(group_size, length - group_size + 1, group_size):
                        if num_str[i:i+group_size] != first_group:
                            all_equal = False
                            break

                    if all_equal:
                        invalid_id_sum += num
                        print(num, " group size: ", group_size)
                        break

                group_size += 1

    print("Sum: ", invalid_id_sum)

if __name__ == "__main__":
    solve()

"""
The idea is to check different sized groups
in a number.

- If length is 1, not invalid
- If set(num_string) is of length 1, invalid (1 digit repeated)
- Then we check groups (only those satisfying num_string_length % group_size == 0
"""
