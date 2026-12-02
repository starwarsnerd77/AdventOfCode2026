instructions = open("input.txt")

instructions_individual = list(instructions.read().strip())

waypoints = list("roygbv")

distance = 0

position = "r"

for instruction in instructions_individual:
    if instruction == "":
        break
    if instruction == position:
        distance += 6
    elif (wi:=waypoints.index(instruction)) > (pi:=waypoints.index(position)):
        distance += (wi-pi)
    else:
        distance += 6 - waypoints.index(position) + waypoints.index(instruction)
    position = instruction

print(distance)
