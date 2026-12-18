barcodes = open("input.txt").readlines()

# barcodes = ["rro??",
#             "?g",
#             "?g???",
#             "??r?????",
#             "??g?",
#             "??",
#             "yy?v?o",
#             "???v",
#             "b?g??",
#             "?y??v?or",
#             "????r?o",
#             "??",
#             "?????",
#             "?r??v?r"]


MEGA_BARCODE = ""
COLORS = "ROYGBV"

for barcode in barcodes:
    MEGA_BARCODE += barcode.strip()

code = ""

patterns = dict()

for instruction in MEGA_BARCODE:
    toDelete = []
    toAdd = []
    for p in patterns:
        if instruction != "?" and p[patterns[p]] == "?":
            toDelete.append(p)
            toAdd.append((p[:patterns[p]] + instruction + p[patterns[p]+1:], patterns[p]+1 if patterns[p]+1 < len(p) else 0))
        elif instruction == p[patterns[p]] or instruction == "?" or p[patterns[p]] == "?":
            patterns[p] += 1
            if patterns[p] == len(p):
                patterns[p] = 0
        else:
            toDelete.append(p)

    for i in toDelete:
        patterns.pop(i)

    for i in toAdd:
        patterns[i[0]] = i[1]

    code += instruction
    patterns[code] = 0

print(len(min(patterns.items(), key=lambda x: len(x[0]))[0]))