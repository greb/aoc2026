import itertools

colors = 'roygbv'

def parse(inp):
    return inp.splitlines()

def check(code):
    for n in range(1, len(code)+1):
        cols = list(itertools.batched(code, n))
        rows = list(itertools.zip_longest(*cols, fillvalue='?'))
        unique = [sum(c in row for c in colors) <= 1 for row in rows]
        if all(unique):
            return n

def part1(inp):
    return sum(map(check, inp))

def part2(inp):
    inp = ''.join(inp)
    return check(inp)
