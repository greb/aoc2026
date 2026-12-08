import math

def parse(inp):
    seed, *nums = (line.split()[-1] for line in inp.splitlines())
    s, n = map(int, nums)
    return seed, s, n


def solve(seed, s, l, offset=0):
    s += offset
    def char(p):
        p -= 1
        while p >= len(seed):
            p -= len(seed)
            # inverse triangle number
            k = (math.isqrt(1 + 8*p) - 1) // 2
            # triangle number
            t = k*(k+1)//2
            # previous position (with flip)
            p = t + (2*k - p)
        return seed[p]
    return ''.join(map(char,range(s, s+l)))


def part1(params):
    return solve(*params)

def part2(params):
    return solve(*params, offset=100000000000000)
