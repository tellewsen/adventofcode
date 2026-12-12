import numpy as np


def solver(myinput):
    return p1(myinput), p2(myinput)


example = """
"""


def p1(myinput: str):
    lines = myinput.strip().split("\n")
    # lines types:
    # acc = acc + 1243719129
    # acc = acc + -99453706480607 if acc > 44563714510752
    # acc = -10009853134004 - acc
    acc = 2026
    for i, line in enumerate(lines):
        if "if acc" in line:
            lines[i] = lines[i] + " else acc"
        lines[i] = lines[i][5:]
    for line in lines:
        print(acc, line)
        acc = eval(line, {"acc": acc})

    return acc


def p2(myinput: str):
    return
