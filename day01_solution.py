import math
from collections import Counter

def solution_v1():
    # Day 1 solution v1

    lines_dict = {}

    with open("day01_input.txt", "r") as file:
        for line in file:
            n = int(line.strip())
            if n in lines_dict:
                lines_dict[n] += 1
            else:
                lines_dict[n] = 1

    sorted_numbers = sorted(lines_dict, key=lines_dict.get)

    print(math.prod(sorted_numbers[-3:]))
    print(math.prod(sorted_numbers[:3]))


def solution_v2():
    # Day 1 solution v2

    with open("day01_input.txt", "r") as file:
        cnt = Counter(int(line) for line in file)

    sorted_numbers = sorted(cnt, key=cnt.get)

    print(math.prod(sorted_numbers[-3:]))
    print(math.prod(sorted_numbers[:3]))
