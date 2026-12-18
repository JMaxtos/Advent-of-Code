SEQUENCE = list("roygbv")


def partOne():
    distance = 0
    robot_position = 0

    with open("input.txt", "r") as input:
        input = input.read().strip()
    for clr in input:
        robot_position += 1
        distance += 1
        while SEQUENCE[robot_position % len(SEQUENCE)] != clr:
            robot_position += 1
            distance += 1
    return distance


def partTwo():
    distance = 0
    color = SEQUENCE[0]

    with open("input.txt", "r") as f:
        colors = list(f.read().strip())

    while len(colors) > 0:
        while color in colors:
            distance += 6
            colors.remove(color)
        max_steps = 0
        best_color = None
        if len(colors) > 0:
            for c in colors:
                steps = ((SEQUENCE.index(c) - SEQUENCE.index(color) - 1) % 6) + 1

                if steps > max_steps:
                    max_steps = steps
                    best_color = c
            distance += max_steps
            color = best_color
            colors.remove(best_color)
    return distance


FILENAME = input("Insert name File (.txt): ")
file = open(FILENAME)
print(f"Part One Result: {partOne()}")
file = open(FILENAME)
print(f"Part Two Result: {partTwo()}")
