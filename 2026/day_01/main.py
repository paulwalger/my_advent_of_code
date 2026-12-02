# https://adventofcode.com/2026/day/1

from collections import Counter
from math import prod
from pathlib import Path

# parse input

data = map(int, (Path(__file__).parent / "input.txt").read_text().splitlines())
sorted_ids = [id for id, _ in Counter(data).most_common()]

# part 1 - finding the three most common ids

result = prod(sorted_ids[:3])
print(f"Part 1: {result}")

# part 2  - finding the three least common ids

result = prod(sorted_ids[-3:])
print(f"Part 2: {result}")
