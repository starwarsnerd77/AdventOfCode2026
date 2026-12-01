import math

inventory = open("input.txt")

inventory_count = {}

for item in inventory:
    if int(item) in inventory_count:
        inventory_count[int(item)] += 1
    else:
        inventory_count[int(item)] = 1

print(math.prod(i[0] for i in sorted(inventory_count.items(), key=lambda item: item[1], reverse=True)[:3]))