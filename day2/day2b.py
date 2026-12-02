instructions = open("input.txt")

instructions_individual = list(instructions.read().strip())

instruction_count = {}

for instruction in instructions_individual:
    if instruction in instruction_count.keys():
        instruction_count[instruction] += 1
    else:
        instruction_count[instruction] = 1

custom_order = list("rvbgyo")

instructions_individual = [item for sublist in [list(i[0]*i[1]) for i in sorted(instruction_count.items(), key=lambda item: custom_order.index(item[0]))] for item in sublist]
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
