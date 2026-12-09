import numpy as np


def solver(myinput):
    return p1(myinput), p2(myinput)


DR = "F"
DL = "7"
UR = "L"
UL = "J"
UD = "|"
LR = "-"
OBSTRUCTION = "#"
DAMAGED = "."

OFFSETS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
POINTS_IN = {"U": {DL, DR, UD}, "D": {UL, UR, UD}, "L": {UR, DR, LR}, "R": {UL, DL, LR}}
SHAPES = {
    frozenset("LR"): LR,
    frozenset("UD"): UD,
    frozenset("DR"): DR,
    frozenset("DL"): DL,
    frozenset("UR"): UR,
    frozenset("UL"): UL,
}
PRINTPRICE = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def resolve(board, i: int, j: int):
    height, width = board.shape
    into, possible = [], []
    for side, (di, dj) in OFFSETS.items():
        y, x = i + di, j + dj
        v = board[y, x] if 0 <= y < height and 0 <= x < width else OBSTRUCTION
        if v in POINTS_IN[side]:
            into.append(side)
            possible.append(side)
        elif v == DAMAGED:
            possible.append(side)
    if len(into) == 2:
        return SHAPES[frozenset(into)]
    if len(possible) == 2:
        return SHAPES[frozenset(possible)]
    return None


def mutate_board(board):
    changed = True
    width = board.shape[1]
    height = board.shape[0]
    while changed:
        changed = False
        # Implement the mutation logic here
        for i in range(height):
            for j in range(width):
                if board[i, j] != DAMAGED:
                    continue
                # check if the cell can be mutated based on its neighbors
                new_value = resolve(board, i, j)
                if new_value and new_value != board[i, j]:
                    board[i, j] = new_value
                    changed = True


example = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


def p1(myinput: str):
    board = np.array([list(line) for line in myinput.strip().split("\n")])
    mutate_board(board)
    with open("output.txt", "w") as f:
        f.writelines("".join(row) + "\n" for row in board)

    # calculate the cost
    cost = 0
    for i in range(board.shape[0]):
        for j in range(board.shape[1]):
            if board[i, j] in (DAMAGED, OBSTRUCTION):
                continue
            position_factor = 1 + 1000 * j + i
            cost += position_factor * PRINTPRICE[board[i, j]]
    return cost


def p2(myinput: str):
    return
