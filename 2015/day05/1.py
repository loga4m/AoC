import sys
import time

def is_nice(string: str) -> bool:
    vowel_count = 0
    in_arow_count = 0
    vowels = set("aeiou")
    disallowed = {"ab", "cd", "pq", "xy"}

    for i in range(len(string) - 1):
        ch = string[i]
        if ch in vowels:
            vowel_count += 1
        next_ch = string[i + 1]
        if ch == next_ch:
            in_arow_count += 1
        if (ch + next_ch) in disallowed:
            return False

    if string[len(string) - 1] in vowels:
        vowel_count += 1

    return (vowel_count >= 3) and (in_arow_count >= 1)

def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    verdicts = [int(is_nice(string)) for string in content]

    print(sum(verdicts))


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
    start = time.perf_counter()
    solve(file_path)
    end = time.perf_counter()
    print(f"Took {end - start} seconds.")
