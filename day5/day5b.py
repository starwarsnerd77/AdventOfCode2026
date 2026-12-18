buttons = open("input.txt").read().strip()
# buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

buttons = buttons.split(" ")

numbers_reached = set()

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
    if len(str(result)) > 4:
        return n
    return result

def find_nums(n):
    numbers_reached = set()
    n_stack = [n]
    while n_stack:
        c = n_stack.pop()
        if c > 9999 or c in numbers_reached:
            continue
        numbers_reached.add(c)
        for b in buttons:
            n_stack.append(pressButton(b[1:-1], c))
    print(sum(numbers_reached))

find_nums(0)
