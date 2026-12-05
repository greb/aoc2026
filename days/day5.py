import itertools

def parse(inp):
    cmds = inp.strip().split(' ')
    return [cmd[1:-1] for cmd in cmds]


def eval_cmd(cmd, val):
    i_val = int(val)
    if cmd == 'bksp':
        if len(val) > 1:
            return val[:-1]
        return '0'
    elif cmd == 'oct':
        return f'{i_val:o}'
    elif '->' in cmd:
        a,b = cmd.split('->')
        return val.replace(a, b)
    elif cmd[0] == '/':
        rhs = int(cmd[1:])
        return str(i_val // rhs)
    elif cmd[0] == '*':
        rhs = int(cmd[1:])
        return str(i_val * rhs)
    else:
        if val == '0':
            return cmd
        return val + cmd

def part1(cmds):
    found = set()
    for n in range(4):
        for seq in itertools.product(cmds, repeat=n):
            val = '0'
            for cmd in seq:
                val = eval_cmd(cmd, val)
            found.add(int(val))
    return sum(found)


def part2(cmds):
    found = set()
    stack = ['0']

    while stack:
        curr = stack.pop()
        found.add(int(curr))
        for cmd in cmds:
            nxt = eval_cmd(cmd, curr)
            if len(nxt) <= 4 and int(nxt) not in found:
                stack.append(nxt)
    return sum(found)
