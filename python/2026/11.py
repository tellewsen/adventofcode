def solver(myinput):
    return p1(myinput), p2(myinput)


def p1(myinput: str):
    """Do it the dumb way with eval"""
    lines = myinput.strip().split("\n")
    acc = 2026
    for i, line in enumerate(lines):
        if "if acc" in line:
            lines[i] = lines[i] + " else acc"
        lines[i] = lines[i][6:]
    for line in lines:
        acc = eval(line, {"acc": acc})
    return acc


def reverse_operation(acc: tuple[int, int], operation):
    a, b, c = operation.split()
    if b == "+":
        return (acc[0] - int(c), acc[1] - int(c))
    elif b == "-":
        return (int(a) - acc[1], int(a) - acc[0])
    return acc


def p2(myinput: str):
    """Find all initial values of acc that result in 2026 after processing the instructions."""
    lines = myinput.strip().split("\n")

    # parse the lines
    parsed_lines = []
    for line in lines:
        if "if acc" in line:
            condition = line.split("if acc")[1].strip()
            operation = line.split("if acc")[0].strip()[6:]
            parsed_lines.append((operation, condition))
        else:
            parsed_lines.append((line[6:], None))

    # go through lines backwards, reversing the calculations
    # everything has to be done with ranges to be performant enough
    target_ranges = {(2026, 2026)}
    for i, line in enumerate(reversed(parsed_lines)):
        predecessor_ranges = set()
        operation, condition = line
        print(f"Line {i}: operation={operation}, condition={condition}")
        for target_range in target_ranges:
            candidate = target_range
            if condition is None:
                candidate = reverse_operation(target_range, operation)
                predecessor_ranges.add(candidate)
            else:
                unchanged_range = candidate
                changed_range = reverse_operation(candidate, operation)
                comparison, threshold = condition.split()
                threshold = int(threshold)

                if comparison == "<":
                    # Changed values must be < number.
                    start, end = changed_range
                    end = min(end, threshold - 1)
                    if start <= end:
                        predecessor_ranges.add((start, end))

                    # Unchanged values must be >= number.
                    start, end = unchanged_range
                    start = max(start, threshold)
                    if start <= end:
                        predecessor_ranges.add((start, end))

                elif comparison == ">":
                    # Changed values must be > number.
                    start, end = changed_range
                    start = max(start, threshold + 1)
                    if start <= end:
                        predecessor_ranges.add((start, end))

                    # Unchanged values must be <= number.
                    start, end = unchanged_range
                    end = min(end, threshold)
                    if start <= end:
                        predecessor_ranges.add((start, end))

        # merge overlapping and adjacent intervals
        merged_ranges = []
        for start, end in sorted(predecessor_ranges, key=lambda x: x[0]):
            if not merged_ranges:
                merged_ranges.append((start, end))
            else:
                last_start, last_end = merged_ranges[-1]  # the last range
                if start > last_end + 1:
                    merged_ranges.append((start, end))  # separate range
                else:
                    merged_ranges[-1] = (last_start, max(last_end, end))
        # new set ready for next line
        target_ranges = merged_ranges
    return sum(end - start + 1 for start, end in target_ranges)
