def solve():
    filename: str = input("Filename: ")
    content: list[str] | str = get_content(filename)
    content = content.strip()
    content = content.split("\n")
    
    if len(content[-1]) == 0:
        content = content[:-1]

    ranges = [list(map(int, cnt.split('-'))) for cnt in content if '-' in cnt]

    ranges.sort(key=lambda x: x[0])
    print(ranges)

    merged_ranges = [ranges[0]]

    for rng in ranges[1:]:
        curr_s, curr_e = rng

        lmerged_start, lmerged_end = merged_ranges[-1]

        if curr_s > lmerged_end:
            merged_ranges.append(rng)
            continue
        last_merged = merged_ranges[-1]
        
        last_merged[0] = min(lmerged_start, curr_s)
        last_merged[1] = max(lmerged_end, curr_e)
        merged_ranges[-1] = last_merged

    count: int = 0

    for rng in merged_ranges:
        count += rng[1] - rng[0] + 1

    print(count)

def get_content(filename: str) -> str:
    with open(filename, "r") as src:
        return src.read()


if __name__ == "__main__":
    solve()


"""
Idea:
    - Get unique non-overlapping ranges
Good optimal:
    - First sort by first key: O(nlogn)
    - Merge ranges: O(n)
    - Total: O(nlogn)

Brute force:
    - Get min and max of range start/ends
    - Go through ids in that ranges
        - Go through all ranges and check if id belongs to a range
          - O(n) and O(1) [checking in range(a,b)]
        Total: O(n^2) (if min max start/end makes us at the very extremes)
"""
