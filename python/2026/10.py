from math import prod

D = (-1, 0)
U = (1, 0)
L = (0, -1)
R = (0, 1)
GOAL = "S"
WALL = "#"


def solver(myinput):
    return p1(myinput), p2(myinput)


def parse_boards(myinput: str):
    boards = myinput.strip().split("\n\n")
    return [[list(line) for line in b.split("\n")] for b in boards]


example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""


def direct_walk(boards):
    board_sums = []
    for board in boards:
        robot_starts = [
            (r, c)
            for r, row in enumerate(board)
            for c, val in enumerate(row)
            if val == "@"
        ]
        path_lengths = []
        for robot in robot_starts:
            r, c = robot
            # find shortest path from start to an S
            visited = set()
            queue = [(r, c, 0)]
            while queue:
                r, c, dist = queue.pop(0)
                if (r, c) in visited:
                    continue
                visited.add((r, c))
                if board[r][c] == GOAL:
                    path_lengths.append(dist)
                    break
                for dr, dc in [D, U, L, R]:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < len(board)
                        and 0 <= nc < len(board[0])
                        and board[nr][nc] != WALL
                    ):
                        queue.append((nr, nc, dist + 1))

        board_sums.append(sum(path_lengths))
    return prod(board_sums)


def p1(myinput: str):
    boards = parse_boards(myinput)
    result = direct_walk(boards)
    return result


def broadcast_walk(boards):
    return


def p2(myinput: str):
    ex = parse_boards(example)
    result_example = broadcast_walk(ex)
    print("Example result:", result_example)
    print("Example is " + ("correct" if result_example == 48384 else "incorrect"))
    boards = parse_boards(myinput)
    result = broadcast_walk(boards)
    print("Actual result:", result)

    return result
