def solution_v1():
    # Day 3 solution v1

    forest = []

    with open("day03_input.txt", "r") as file:
        forest = [line.strip() for line in file]

    squares = 0

    for i in range(len(forest)):
        for j in range(len(forest[0])):

            if forest[i][j] != "#":
                continue

            for k in range(len(forest)):
                for l in range(len(forest[0])):

                    if forest[k][l] != "#" or (i, j) == (k, l):
                        continue

                    dy = k - i
                    dx = l - j

                    (x1, y1) = (l - dy, k + dx)
                    (x2, y2) = (j - dy, i + dx)

                    if (min(y1, y2) < 0 or max(y1, y2) >= len(forest) or
                        min(x1, x2) < 0 or max(x1, x2) >= len(forest[0])):
                        continue

                    if (forest[y1][x1] == "#" and forest[y2][x2] == "#"):
                        squares += 1

    print(squares // 4)


def solution_v2():
    # Day 3 solution v2

    forest = []

    with open("day03_input.txt", "r") as file:
        forest = [line.strip() for line in file]

    trees = set()

    for i in range(len(forest)):
        for j in range(len(forest[0])):
            if forest[i][j] == "#":
                trees.add((i, j))

    squares = 0

    for (i, j) in trees:
        for (k, l) in trees:

            if (i, j) == (k, l):
                continue

            dy = k - i
            dx = l - j

            (x1, y1) = (l - dy, k + dx)
            (x2, y2) = (j - dy, i + dx)

            if (y1, x1) in trees and (y2, x2) in trees:
                squares += 1

    print(squares // 4)
