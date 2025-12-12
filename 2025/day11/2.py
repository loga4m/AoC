import sys
import time
from pprint import pp
from graphlib import TopologicalSorter


memo: dict[tuple[str, str], int] = {}


def solve(file_path) -> None:
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    dag: dict[str, list[str]] = {
        cnt.split(":")[0]:
            cnt.split(":")[1].strip().split(" ")
        for cnt in content
    }

    print(
        "Paths: ",
        count_total_paths(
            dag,
            ("svr", "out"),
            ("dac", "fft")
        )
    )


def count_total_paths(
    dag: dict[str, list[str]],
    pair: tuple[str, str], must_see: tuple[str, str]
) -> int:

    paths_to_n1: int = count_paths_between_nodes(dag, (pair[0], must_see[0]))
    paths_from_n1_to_n2: int = count_paths_between_nodes(dag, must_see)
    paths_to_end: int = count_paths_between_nodes(dag, (must_see[1], pair[1]))

    total1 = paths_to_n1 * paths_to_end * paths_from_n1_to_n2

    if total1 > 0:
        return total1

    paths_to_n2: int = count_paths_between_nodes(dag, (pair[0], must_see[1]))
    paths_from_n2_to_n1: int = count_paths_between_nodes(dag, (must_see[1], must_see[0]))
    paths_to_end2: int = count_paths_between_nodes(dag, (must_see[0], pair[1]))

    total2 = paths_to_n2 * paths_to_end2 * paths_from_n2_to_n1

    return total2


def count_paths_between_nodes(
    dag: dict[str, list[str]],
    pair: tuple[str, str]
) -> int:
    if pair in memo:
        return memo[pair]
    sub_graph: list[str] = dag.get(pair[0], [])

    if sub_graph is None or len(sub_graph) == 0:
        return 0
    if pair[1] in sub_graph:
        return 1

    path_sum = 0
    for node in sub_graph:
        current_pair: tuple[str, str] = (node, pair[1])
        res: int = 0

        if current_pair in memo:
            res = memo[current_pair]
        else:
            res = count_paths_between_nodes(dag, current_pair)
            memo[current_pair] = res
        path_sum += res

    memo[pair] = path_sum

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


"""
Idea:
    - Split the path into three segments and multiply outputs.
      Use memoization to optimize.
"""
