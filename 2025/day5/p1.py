def solve():
    filename: str = input("Filename: ")
    content: list[str] | str = get_content(filename)
    content = content.strip()
    content = content.split("\n")
    
    if len(content[-1]) == 0:
        content = content[:-1]

    blank = content.index('')
    ranges = content[:blank]
    ids = content[blank + 1:]

    ranges = [
        range(
            int(cnt.split('-')[0]),
            int(cnt.split('-')[1]) + 1
        ) for cnt in ranges
    ]

    ids = list(map(int, ids))
    print(ids)

    count: int = 0
    print(ranges)

    for id_ in ids:
        for rng in ranges:
            if id_ in rng:
                count += 1
                break

    print("Count: ", count)


def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()
