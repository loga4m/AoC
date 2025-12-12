import sys
import time
from pprint import pp

def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    dag: dict[str, list[str]] = {
        cnt.split(":")[0]:
            cnt.split(":")[1].strip().split(" ")
        for cnt in content
    }

    print("Number of paths: ", calculate_paths(dag, ("you", "out")))


def calculate_paths(
    dag: dict[str, list[str]],
    pair: tuple[str, str]
) -> int:
    sub_graph: list[str] = dag[pair[0]]

    if pair[1] in sub_graph:
        return 1
    if len(sub_graph) == 0:
        return 0

    path_sum = 0
    for node in sub_graph:
        path_sum += calculate_paths(dag, (node, pair[1]))

    return path_sum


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
