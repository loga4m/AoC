from dataclasses import dataclass
import sys
import math
import pprint


@dataclass
class Point:
    x: float
    y: float
    z: float


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size)) # every element is initially its own parent
        self.size = [1] * size # components for roots: cmp rooted at i in parent has size[i] elements in it

    def find(self, x):
        """
        Returns the component (root) index where x is
        located in.
        """
        if self.parent[x] != x:
            # Update to actual component index (root)
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        """
        Merges subtrees rooted at x and y.
        The smaller subtree gets merged to the
        larger subtree, i.e. to its root in this structure.
        Returns: bool
        """
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False # not merged

        if self.size[root_x] < self.size[root_y]:
            root_x, root_y = root_y, root_x # swap to make root_x largest

        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]
        return True


def solve(file_path):
    content: str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    points: list[Point] = []

    for cnt in content:
        x, y, z = list(map(int, cnt.strip().split(",")))
        points.append(
            Point(x, y, z)
        )

    distances: set[tuple[float, Point, Point]] = []

    for i in range(len(points) - 1):
        for j in range(i + 1, len(points)):
            p1 = points[i]
            p2 = points[j]

            distance: float = math.sqrt(
                pow(p1.x - p2.x, 2) +
                pow(p1.y - p2.y, 2) +
                pow (p1.z - p2.z, 2)
            )

            distances.append(
                (distance, i, j)
            )

    distances.sort(key=lambda x: x[0])

    uf = UnionFind(len(points))
    stop_pairs = (None, None)

    for dist, i, j in distances:
        if max(uf.size) != len(points):
            uf.union(i, j)
        if max(uf.size) == len(points):
            stop_pairs = (i, j)
            break

    print(points[i].x * points[j].x)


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
    solve(file_path)
