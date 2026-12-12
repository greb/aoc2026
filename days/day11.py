def parse(inp):
    instrs = []
    for line in inp.splitlines():
        line = line.split()
        op = line[3]
        if op == '+':
            val = int(line[4])
        else:
            val = int(line[2])
        if len(line) == 9:
            cmp = line[7]
            cmp_val = int(line[8])
            instrs.append((op, val, cmp, cmp_val))
        else:
            instrs.append((op, val))
    return instrs


def part1(instrs):
    acc = 2026
    for instr in instrs:
        op, val, *cond = instr
        if cond:
            cmp, cmp_val = cond
            if cmp == '<' and (acc >= cmp_val):
                continue
            if cmp == '>' and (acc <= cmp_val):
                continue
        if op == '+':
            acc = acc + val
        elif op == '-':
            acc = val - acc
    return acc


def part2(instrs):
    target = 2026
    curr = [target, target+1]
    for instr in reversed(instrs):
        op, val, *cond = instr
        if op == '+':
            nxt = [v - val for v in curr]
        elif op == '-':
            nxt = [val - v+1 for v in reversed(curr)]
        if not cond:
            curr = nxt
            continue

        cmp, cmp_val = cond
        cut = cmp_val + (cmp == '>')
        l, r = (curr, nxt) if cmp == '>' else (nxt,curr)
        l = [v for v in l if v < cut]
        r = [v for v in r if v > cut]
        n = len(l) + len(r)
        curr = l + ([cut] if n%2 else []) + r

    return sum(curr[1::2]) - sum(curr[::2])


