import sys
import time

def is_nice(string: str) -> bool:
    pairs: dict[str, list[tuple[int, int]]] = dict()

    alternating_letter_count = 0

    for i in range(len(string) - 1):
        pair = string[i] + string[i + 1]
        if not (pair in pairs):
            pairs[pair] = []
        pairs[pair].append((i, i + 1))
        if i < len(string) - 2 and string[i] == string[i + 2]:
            alternating_letter_count += 1

    pair_repeats = False

    for pair_positions in pairs.values():
        curr_count = 1
        pair_positions.sort(key=lambda pos: pos[0])
        for i in range(len(pair_positions) - 1):
            curr_pos = pair_positions[i]
            next_pos = pair_positions[i + 1]
            if curr_pos[1] < next_pos[0]:
                curr_count += 1
            if curr_count == 2:
                break
        if curr_count == 2:
            pair_repeats = True
            break

    return pair_repeats and alternating_letter_count >= 1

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
