def partOne(file):
    with open("input.txt", "r") as input:
        id_values = input.read().split("\n")
    ids = {}
    for id in id_values:
        if id not in ids:
            ids.setdefault(id, 0)
        ids[id] += 1

    ids = dict(sorted(ids.items(), key=lambda item: item[-1], reverse=True))
    top_3 = dict(list(ids.items())[:3])
    result = 1
    for i in top_3:
        result *= int(i)
    return result


def partTwo(file):
    with open("input.txt", "r") as input:
        id_values = input.read().split("\n")
    ids = {}
    for id in id_values:
        if id not in ids:
            ids.setdefault(id, 0)
        ids[id] += 1

    ids = dict(sorted(ids.items(), key=lambda item: item[-1], reverse=False))
    top_3 = dict(list(ids.items())[:3])
    result = 1
    for i in top_3:
        result *= int(i)
    return result


FILENAME = input("Insert name File (.txt): ")
file = open(FILENAME)
print(f"Part One Result: {partOne(file)}")
file = open(FILENAME)
print(f"Part Two Result: {partTwo(file)}")
