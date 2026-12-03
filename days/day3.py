import itertools

def parse(inp):
    trees = set()
    lines = inp.splitlines()
    h, w = len(lines), len(lines[0])
    for y,line in enumerate(lines):
        for x,ch in enumerate(line):
            if ch == '#':
                trees.add((x,y))
    return h, w, trees


def part1(forest):
    h, w, trees = forest
    cnt = 0
    for x,y in trees:
        for d in range(1,w):
            if (x+d, y) in trees and (x,y+d) in trees and (x+d,y+d) in trees:
                cnt += 1
    return cnt


def part2(forest):
    h, w, trees = forest
    cnt = 0
    for x1,y1 in trees:
        for x2,y2 in trees:
            dx = x2-x1
            dy = y2-y1
            if not(dx > 0 and dy >= 0):
                continue
            if (x1-dy, y1+dx) in trees and (x2-dy,y2+dx) in trees:
                cnt += 1
    return cnt
