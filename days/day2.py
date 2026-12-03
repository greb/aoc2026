import collections

waypoints = 'roygbv'

def parse(inp):
    return [waypoints.index(w) for w in inp.strip()]

def dist(a,b):
    d = b-a
    if d < 1:
        d += 6
    return d

def part1(inp):
    s = 0
    for a,b in zip([0]+inp, inp):
        s += dist(a,b)
    return s

def part2(inp):
    cnt = collections.Counter(inp)
    nxt = []
    for n in [0,5,4,3,2,1]:
        nxt += [n]*cnt[n]
    return part1(nxt)
