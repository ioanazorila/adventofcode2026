import math

lines_dict = {}

with open("day01_input.txt","r") as file:
    for line in file:
        n = int(line.strip())
        if n in lines_dict:
            lines_dict[n] += 1
        else:
            lines_dict[n] = 1

sorted_numbers = sorted(lines_dict, key=lines_dict.get)

print(math.prod(sorted_numbers[-3:]))
print(math.prod(sorted_numbers[:3]))
