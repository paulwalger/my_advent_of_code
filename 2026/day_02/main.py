# https://adventofcode.com/2026/day/2

from pathlib import Path

# parse input

program = (Path(__file__).parent / "input.txt").read_text().strip()

pattern = "roygbv"
v = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def distance(letter_1, letter_2):
    """return distance between two letters in pattern"""
    v_1, v_2 = v[letter_1], v[letter_2]
    if v_1 == v_2:
        return 6
    if v_1 > v_2:
        return 6 - v_1 + v_2
    return v_2 - v_1


# part 1

total_distance = 0
waypoint = "r"

for instruction in program:
    d = distance(waypoint, instruction)
    total_distance += d
    waypoint = instruction

print(total_distance)

# part 2


def max_distance(letter_1, instructions):
    max_instruction, max_d = None, 0
    for instruction in instructions:
        d = distance(letter_1, instruction)
        if d > max_d:
            max_instruction, max_d = instruction, d

    return max_instruction, max_d


rearrange_program = ""
length_program = len(program)
waypoint = "r"
total_distance = 0

for _ in range(length_program):
    remaining_instructions = set(program)
    waypoint, d = max_distance(waypoint, remaining_instructions)
    total_distance += d
    if waypoint:
        rearrange_program += waypoint
        program = program.replace(waypoint, "", 1)

print(total_distance)
