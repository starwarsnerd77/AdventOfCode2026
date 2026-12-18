barcodes = open("input.txt").readlines()

instruction_options = "roygbv"
number_of_instructions = 0
results = {}

def cost_of_instructions(code):
    pattern = ""
    pattern_i = 0
    possible_pattern = ""

    for instruction in code:
        if pattern == "":
            pattern += instruction
        elif instruction != pattern[pattern_i]:     # if instruction is distinct
            if possible_pattern != "":                  # if possible pattern is not empty
                possible_pattern += instruction
                while pattern[:len(possible_pattern)] != possible_pattern:
                    pattern += possible_pattern[0]
                    possible_pattern = possible_pattern[1:]
                pattern_i = len(possible_pattern)
            else:                                       # possible pattern is empty
                pattern += instruction
                pattern_i = 0
        elif pattern[pattern_i] == instruction:     # if in line with the pattern
            possible_pattern += instruction
            pattern_i += 1
            if pattern_i == len(pattern):
                pattern_i = 0
        else:
            print("Error: unexpected edge case")

    return len(pattern)

def generate_matrix(code):
    question_mark_matrix = {}
    for i in range(len(code)):
        if code[i] == "?":
            question_mark_matrix[i] = "r"
    return list(question_mark_matrix.items())

def replace_question_mark(item, code):
    new_code = code[:item[0]] + item[1] + code[item[0]+1:]
    return new_code

def find_cheapest_option(matrix, code, result: set):
    if "?" not in code:
        cost = cost_of_instructions(code)
        return result.add(cost)
    
    item = matrix[0]
    for i in range(6):
        item = (item[0], instruction_options[i])
        find_cheapest_option(matrix[1:], replace_question_mark(item, code), result)

def main(code):
    number_of_instructions = 0
    code = code.strip()
    results[code] = set()
    if set(code) == set("?"):
        results[code].add(1)
    elif "?" in code:
        question_mark_matrix = generate_matrix(code)
        find_cheapest_option(question_mark_matrix, code, results[code])
    else:
        results[code].add(cost_of_instructions(code))

    number_of_instructions += min(results[code])
    return(number_of_instructions)

total = 0
for barcode in barcodes:
    total += main(barcode.strip())
print(total)