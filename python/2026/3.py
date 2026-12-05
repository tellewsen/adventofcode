def solver(myinput):
    return p1(myinput), p2(myinput)


def p1(myinput: str):
    grid = [list(line) for line in myinput.strip().split("\n")]
    tree = "#"
    corner_candidates = {
        (r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == tree
    }
    count = 0
    # Assume first corner is the upper left corner
    # Upper right corner must have same row as the first corner
    # We are making squares, not rectangles, so distance down must equal distance right
    for i, candidate in enumerate(corner_candidates):
        row, col = candidate
        upper_right_candidates = [
            c for c in corner_candidates if c[0] == row and c[1] > col
        ]
        for ur in upper_right_candidates:
            _, ur_col = ur
            side_length = ur_col - col
            ll = (row + side_length, col)
            expected_lr = (row + side_length, ur_col)
            if ll in corner_candidates and expected_lr in corner_candidates:
                count += 1
    return count


def p2(myinput: str):
    grid = [list(line) for line in myinput.strip().split("\n")]
    tree = "#"
    corner_candidates = {
        (r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == tree
    }
    count = 0
    # We now need to find squares assuming that the squares can be rotated
    # For each pair of corner candidates, treat them as one side of a square
    # and check if the other two corners exist after a 90 degree rotation.
    for r1, c1 in corner_candidates:
        for r2, c2 in corner_candidates:
            if (r2, c2) == (r1, c1):
                continue
            dr, dc = r2 - r1, c2 - c1  # side from p1 to p2
            # Down and right sides only so we don't double count squares
            if not (dr >= 0 and dc > 0):
                continue
            rot_r, rot_c = -dc, dr  # rotated 90 degrees

            p3 = (r1 + rot_r, c1 + rot_c)  # p1 + rotated
            p4 = (r2 + rot_r, c2 + rot_c)  # p2 + rotated (same rotation, other end)

            if p3 in corner_candidates and p4 in corner_candidates:
                count += 1
    return count
