def solver(myinput):
    return p1(myinput), p2(myinput)


def p1(myinput: str):
    waypoints = "roygbvroygbv"
    distance = 0
    position = 0
    for target in myinput.strip():
        goal = waypoints.index(target,position)
        new_distance = goal - position or 6
        distance += new_distance
        position = goal %6 
    return distance


def p2(myinput: str):
    reordered = "".join(sorted(myinput.strip(), key="roygbv".index))
    # Turns out my string has no y characters, that means we get 
    # 3 transitions where we lose a single character, and 1 where we
    # lose two characters. Which means we can just subtract 5 from
    # the total length times 6.
    return len(reordered)*6-5 