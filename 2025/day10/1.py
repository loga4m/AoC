import sys
import time
from pprint import pp
from dataclasses import dataclass


@dataclass
class Machine:
    goal: list[int]
    ideal_button: tuple[int, ...]
    buttons: list[tuple[int, ...]]
    joltages: tuple[int, ...]


def solve(file_path):
    content: list[str] | str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    machines: list[Machine] = []

    for cnt in content:
        goal, *buttons, joltages = cnt.split(" ")
        goal = [1 if light == '#' else 0 for light in goal.strip("[]")]
        buttons = [tuple(map(int, btn.strip("()").split(","))) for btn in buttons]
        joltages = tuple(int(j) for j in joltages.strip("{}").split(","))
        machines.append(
            Machine(
                goal=goal, buttons=buttons, joltages=joltages,
                ideal_button=tuple(i for i in range(len(goal)) if goal[i] == 1)
            )
        )

    presses: int = 0

    for machine in machines:
        presses += count_min_press(machine)

    print(f"{presses=}")


def count_min_press(machine: Machine) -> int:
    if machine.ideal_button in machine.buttons:
        return 1

    size: int = len(machine.goal)
    ops: int = len(machine.buttons)
    mask_comb_num: int = 2**(ops) - 1

    min_size: int = ops

    for mask in range(3, mask_comb_num):
        state: list[int] = [0] * size
        for opidx in range(ops):
            if (mask >> opidx) & 1:
                for idx in machine.buttons[opidx]:
                    state[idx] ^= 1

        if state == machine.goal:
            min_size = min(min_size, bin(mask).count("1"))

    return min_size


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
    - Since the input size is considerably small, we can use bit masking
      for selecting combinations of operations.
      Also, we don't use any opration more than once as it would have
      net 0 effect.
"""
