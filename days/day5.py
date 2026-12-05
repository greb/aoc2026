import itertools

def parse(inp):
    cmds = inp.strip().split(' ')
    return [parse_cmd(cmd) for cmd in cmds]

def parse_cmd(cmd):
    cmd = [*cmd][1:-1]
    match cmd:
        case 'b',*_:
            return lambda v: v//10
        case 'o',*_:
            return lambda v: int(f'{v:o}')
        case a,'-','>',b:
            return lambda v: int(str(v).replace(a,b))
        case '/',a:
            return lambda v: v // int(a)
        case '*',a:
            return lambda v: v * int(a)
        case a,:
            return lambda v: v*10 + int(a)

def part1(cmds):
    found = set()
    for n in range(4):
        for seq in itertools.product(cmds, repeat=n):
            val = 0
            for cmd in seq:
                val = cmd(val)
            found.add(val)
    return sum(found)

def part2(cmds):
    found = set()
    stack = [0]

    while stack:
        curr = stack.pop()
        found.add(int(curr))
        for cmd in cmds:
            nxt = cmd(curr)
            if nxt <= 9999 and nxt not in found:
                stack.append(nxt)
    return sum(found)
