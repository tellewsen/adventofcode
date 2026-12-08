def solver(myinput):
    return p1(myinput), p2(myinput)


example = """Seed: abcde
Password start: 60
Password length: 8
"""


def p1(myinput: str):
    lines = myinput.strip().split("\n")
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(":")[1])

    i = 0
    while len(seed) < start + length:
        seed += "".join(reversed(seed[i - 1 : i - 1 + i]))
        i += 1
    return seed[start - 1 : start - 1 + length]


def p2(myinput: str):
    return
