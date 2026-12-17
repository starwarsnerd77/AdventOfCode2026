foggy_forest = open("input.txt").readlines()
# foggy_forest = ["#.#", "...", "#.#"]

width = len(foggy_forest[0].strip())
height = len(foggy_forest)

def isSquare(x, y, square_size):
    return foggy_forest[y].strip()[x] == "#" and foggy_forest[y].strip()[x+square_size] == "#" and foggy_forest[y+square_size].strip()[x] == "#" and foggy_forest[y+square_size].strip()[x+square_size] == "#"

def recursive_forest_mapping(square_size):
    if square_size - 1== 0:
        return 0
    total = 0
    for i in range(height - square_size + 1):
        for j in range(width - square_size + 1):
            if isSquare(j, i, square_size - 1):
                total += 1
    return recursive_forest_mapping(square_size-1) + total


print(recursive_forest_mapping(min(width, height)))