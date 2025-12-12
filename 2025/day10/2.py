import sys
import time
from pprint import pp
from dataclasses import dataclass
import pulp
from pulp import PULP_CBC_CMD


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
                ideal_button=joltages # in problem one, it is goal
            )
        )

    presses: int = 0

    for machine in machines:
        presses += count_min_press(machine)

    print(f"{presses=}")


def count_min_press(machine: Machine) -> int:
    if machine.ideal_button in machine.buttons:
        return 1
    size: int = len(machine.joltages)
    ops: int = len(machine.buttons)
    target = [x for x in machine.joltages]
    mask_num = 2**(ops) - 1
    min_presses = 10000


    buttons = machine.buttons
    vectors: list[list[int]] = []
    for i in range(len(buttons)):
        btn = buttons[i]
        vector = [0] * size
        for idx in btn:
            vector[idx] = 1

        vectors.append(vector)

    num_vectors = len(vectors)
    vector_size = len(target)

    prob = pulp.LpProblem("Vector_Combination_For_Target_Problem", pulp.LpMinimize)
    coefficients = pulp.LpVariable.dicts("Coeff", range(num_vectors), lowBound=0, cat="Integer")

    for i in range(vector_size):
        prob += (
            pulp.lpSum(
                [
                    coefficients[j] * vectors[j][i] for j in range(num_vectors)
                ]
            ) == target[i],
            f"Dimension_{i}_Constraint"
        ) # Sets constraint such that vector_component * coeff = target_component

    prob += pulp.lpSum([coefficients[j] for j in range(num_vectors)]), "MinimizeTotalCoeffs"
    prob.solve(PULP_CBC_CMD(msg=False))

    if pulp.LpStatus[prob.status] == "Optimal":
        sum_ = 0
        for j in range(num_vectors):
            sum_ += pulp.value(coefficients[j])
        min_presses = min(min_presses, sum_)

    return int(min_presses)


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
    - As we can see, we need to choose operations
      and their multiplicities such that we get
      all 0 joltage list to the targest joltage list.

      Half-obviously, this is a linear system where
      operations are vectors, and target is the result
      of their linear combination.

      To represent the operations (buttons), we convert
      them to a vector of zeros and ones:
        1 for indices which are in an opreation
        0 for indices which are not in an operation

      If there is a solution and some vectors are in
      fact unnecessary, their coefficients will be 0,
      essentially eliminating non-essentials.
      Since there are multiple solutions, we set
      pulp MILP (mixed-integer linear programming)
      solver to minimize coefficients (and therefore operations).
"""
