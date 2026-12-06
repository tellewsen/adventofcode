def solver(myinput):
    return p1(myinput), p2(myinput)


def calc(a, cmd):
    if cmd.startswith("*"):
        return a * int(cmd[1:])
    elif len(cmd) == 1:
        return int(f"{a}{cmd}")
    elif cmd.startswith("/"):
        return a // int(cmd[1:])
    elif cmd == "oct":
        return int(oct(a)[2:])
    elif cmd == "bksp":
        temp_res = str(a)[:-1]
        if temp_res == "":
            temp_res = "0"
        return int(temp_res)
    elif "->" in cmd:
        c, d = cmd.split("->")
        return int(str(a).replace(c, d))
    raise ValueError(f"Unknown command: {cmd}")


def p1(myinput: str):
    cmds = myinput.strip().replace("[", "").replace("]", "").split(" ")
    results = set()
    for cmd in cmds:
        first_result = calc(0, cmd)
        for cmd2 in cmds:
            second_result = calc(first_result, cmd2)
            for cmd3 in cmds:
                third_result = calc(second_result, cmd3)
                results.add(third_result)
    return sum(results)


def p2(myinput: str):
    cmds = myinput.strip().replace("[", "").replace("]", "").split(" ")
    seen = {0}
    frontier = {0}
    while frontier:
        new = set()
        for a in frontier:
            for cmd in cmds:
                r = calc(a, cmd)
                if r < 10000 and r not in seen:
                    new.add(r)
        seen |= new
        frontier = new
    return sum(seen)
