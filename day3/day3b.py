foggy_forest = open("input.txt").readlines()
# foggy_forest = ["#######", 
#                 "#######", 
#                 "#######",
#                 "#######",
#                 "#######",
#                 "#######",
#                 "#######"]

width = len(foggy_forest[0].strip())
height = len(foggy_forest)

def isSquare(x, y, square_size, rotation):
    # print(y, x, square_size, rotation)
    return foggy_forest[y].strip()[x] == "#" and foggy_forest[y+rotation].strip()[x+square_size-rotation] == "#" and foggy_forest[y+square_size-rotation].strip()[x-rotation] == "#" and foggy_forest[y+square_size].strip()[x+square_size-rotation*2] == "#"

def recursive_forest_mapping(square_size, rotation):
    if square_size - 1 == rotation:
        return 0
    total = 0
    for i in range(height - square_size + 1):
        for j in range(rotation, width - square_size + rotation+1):
            if isSquare(j, i, square_size - 1, rotation):
                total += 1
    return recursive_forest_mapping(square_size-1, rotation) + total


total = 0
for i in range(width-1):
    total += recursive_forest_mapping(min(width, height), i)

print(total)