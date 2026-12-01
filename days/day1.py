import collections
import math

def parse(inp):
    things = [int(line.strip()) for line in inp.splitlines()]
    return collections.Counter(things)

def part1(cnt):
    most = map(lambda x: x[0], cnt.most_common(3))
    return math.prod(most)

def part2(cnt):
    least = map(lambda x: x[0], cnt.most_common()[-3:])
    return math.prod(least)
