from dataclasses import dataclass
import sys
import math
import pprint


@dataclass
class Point:
    x: float
    y: float
    z: float


def solve(file_path):
    target_connections: int = int(input("Enter the number of connections: "))
    content: str = get_content(file_path)
    content = content.strip()
    content = content.split("\n")

    points: list[Point] = []

    for cnt in content:
        x, y, z = list(map(int, cnt.strip().split(",")))
        points.append(
            Point(x, y, z)
        )

    rows: int = len(points)
    cols: int = rows

    distances: set[tuple[float, Point, Point]] = []

    for i in range(len(points) - 1):
        for j in range(i + 1, len(points)):
            p1 = points[i]
            p2 = points[j]

            distance: float = math.sqrt(
                pow(p1.x - p2.x, 2) +
                pow(p1.y - p2.y, 2) +
                pow(p1.z - p2.z, 2)
            )
            distances.append(
                (distance, i, j)
            )

    distances.sort(key=lambda x: x[0])

    clusters: list[set] = []
    point_to_cluster_map: dict[int, int] = dict()

    connections = 0

    for d_i in range(len(distances)):
        if connections == target_connections:
            break

        distance, p1, p2 = distances[d_i]
        p1_cls = point_to_cluster_map.get(p1, None)
        p2_cls = point_to_cluster_map.get(p2, None)

        if p1_cls is None and p2_cls is not None:
            clusters[p2_cls].add(p1)
            point_to_cluster_map[p1] = p2_cls

        elif p2_cls is None and p1_cls is not None:
            clusters[p1_cls].add(p2)
            point_to_cluster_map[p2] = p1_cls

        elif p2_cls is None and p1_cls is None:
            clusters.append({p1, p2})
            cls_i = len(clusters) - 1
            point_to_cluster_map[p1] = cls_i
            point_to_cluster_map[p2] = cls_i

        else:
            if p1_cls != p2_cls:
                clusters[p1_cls] = clusters[p1_cls].union(clusters[p2_cls])
                p2_cluster = clusters[p2_cls]
                # Remap point-to-cluster-ids
                for idx in p2_cluster:
                    point_to_cluster_map[idx] = p1_cls
                clusters[p2_cls] = {}

        connections += 1

    clusters.sort(key=len, reverse=True)
    prod: int = 1
    for cls_ in clusters[:3]:
        prod *= len(cls_)
    print("Product: ", prod)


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

"""
- Derived from scratch solution.
  'Lol, even shorter than UnionFind solution (11.py)'
"""
