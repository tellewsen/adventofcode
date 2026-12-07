def solver(myinput):
    return p1(myinput), p2(myinput)


def make_map(lines) -> dict[str, tuple[int, ...] | tuple[tuple[int, ...], str]]:
    A = {}
    for line in lines:
        key, location = line.split(" is ")
        if location.startswith("between"):
            A_coord, B_coord = location[len("between ") :].split(" and ")
            A[key] = (A_coord, B_coord)
        elif location.startswith("at"):
            coord = location[len("at ") :]
            A[key] = tuple(int(i) for i in coord.split(","))
        else:
            from_coord, rest = location.split(" from ")
            A[key] = tuple(int(i) for i in from_coord.split(",")), rest
    return A


def find_true_coords(A, key="SHOVEL"):
    if key not in A:
        raise ValueError(f"{key} not found in map")
    entry = A[key]
    # If the entry is a "between" type: ('MRG', 'GFMB')
    if isinstance(entry[0], str):
        A_coord, B_coord = entry
        a = find_true_coords(A, A_coord)
        b = find_true_coords(A, B_coord)
        # middle of a and b
        return tuple((x + y) // 2 for x, y in zip(a, b))
    # If the entry is a "from" type: ((136, 4), 'NDRMW')
    if isinstance(entry, tuple) and isinstance(entry[0], tuple):
        from_coord, rest = entry
        b = find_true_coords(A, rest)
        return tuple(x + y for x, y in zip(from_coord, b))
    # If the entry is a "at" type: (17206, 18230)
    if isinstance(entry, tuple) and all(isinstance(i, int) for i in entry):
        return entry
    print(key, entry)
    raise ValueError(f"Unknown entry type for key {key}")


def p1(myinput: str):
    lines = myinput.strip().split("\n")
    A = make_map(lines)
    print(A)
    return ",".join(str(i) for i in find_true_coords(A, "SHOVEL"))


def p2(myinput: str):
    return
