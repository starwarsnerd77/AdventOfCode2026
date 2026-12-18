buttons = open("input.txt").read().strip()
# buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

buttons = buttons.split(" ")

others: list[str] = []

numbers_reached = set()
button_combos = set()

def pressButton(o: str, n: int):
    result = 0
    if len(o) == 1:
            result = int(str(n)+o)
    elif "*" in o:
        result = n * int(o[1])
    elif "/" in o:
        result = n // int(o[1])
    elif "->" in o:
        d1, d2 = o.split("->")
        new_n = ""
        for i in str(n):
            if i == d1:
                new_n += d2
            else:
                new_n += i
        result = int(new_n)
    elif "oct" in o:
        result = int(oct(n)[2:])
    elif "bksp" in o:
        if len(str(n)) == 1:
            result = 0
        else:
            result = int(str(n)[:-1])
    return result

for b in buttons:
    info = b[1:-1]
    others.append(info)

for i in range(1, 4):
    if i == 1:
        for d in others:
            n = pressButton(d, 0)
            button_combos.add(str(n) + ": " + d)
            numbers_reached.add(n)
    elif i == 2:
        for d in others:
            for o in others:
                n = pressButton(d, 0)
                n = pressButton(o, n)
                if n not in numbers_reached:
                    button_combos.add(str(n) + ": " + d + " " + o)
                numbers_reached.add(n)
    elif i == 3:
        for d in others:
            for o1 in others:
                for o2 in others:
                    n = pressButton(d, 0)
                    n = pressButton(o1, n)
                    n = pressButton(o2, n)
                    if n not in numbers_reached:
                        button_combos.add(str(n) + ": " + d + " " + o1 + " " + o2)
                    numbers_reached.add(n)

for bc in sorted(button_combos, key=lambda x: int(x.split(":")[0])):
    print(bc)
print(sum(numbers_reached))