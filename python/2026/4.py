def solver(myinput):
    return p1(myinput), p2(myinput)


WILDCARD = "?"


def is_period(line: str, length: int) -> bool:
    # Check if the line has a repeating pattern of the given length.
    for offset in range(length):
        positions = line[offset::length]
        known_chars = {char for char in positions if char != WILDCARD}
        if len(known_chars) > 1:
            return False
    # If no conflicts were found for any offset, the line has a repeating
    # pattern of the given length and we're done!
    return True


def period(line: str) -> int:
    for length in range(1, len(line)):
        if is_period(line, length):
            return length
    return len(line)


def p1(myinput: str):
    return sum(period(line) for line in myinput.strip().split("\n"))


def p2(myinput: str):
    lines = myinput.strip().replace("\n", "")
    return period(lines)
