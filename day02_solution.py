from collections import Counter

PATTERN = ["r", "o", "y", "g", "b", "v"]

def find_distance(program):
    distance = 0
    prev_color = "r"

    for color in program:
        curr_index = PATTERN.index(color)
        prev_index = PATTERN.index(prev_color)

        if curr_index > prev_index:
            distance += curr_index - prev_index
        else:
            distance += len(PATTERN) + curr_index - prev_index
        prev_color = color

    return distance

with open("day02_input.txt", "r") as file:
    program = file.readline().strip()

print(find_distance(program))

cnt = Counter(program)

new_program = ""

for color in ["r", "v", "b", "g", "y", "o"]:
    new_program += color * cnt[color]

print(find_distance(new_program))
