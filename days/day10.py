import collections

dirs = [(1,0), (0,1), (-1,0), (0,-1)]

def parse_region(lines):
    path = set()
    r,s = [], []
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            p = (x,y)
            if ch != '#': path.add(p)
            if ch == '@': r.append(p)
            if ch == 'S': s.append(p)
    return path, frozenset(r), set(s)

def parse(inp):
    regions = inp.split('\n\n')
    return [parse_region(r.splitlines()) for r in regions]


def part1(regions):
    total_score = 1
    for path, robots, shelters in regions:
        score = 0
        for r in robots:
            queue = collections.deque([r])
            dist = {r: 0}
            while queue:
                curr = queue.pop()
                if curr in shelters:
                    break
                nxt = [tuple(p+d for p,d in zip(curr,dir)) for dir in dirs]
                nxt = [n for n in nxt if n in path and n not in dist]
                for n in nxt:
                    queue.appendleft(n)
                    dist[n] = dist[curr] + 1
            score += dist[curr]
        total_score *= score
    return total_score


def part2(regions):
    total_score = 1
    for path, robots, shelters in regions:
        queue = collections.deque([robots])
        dist = {robots: 0}
        while queue:
            curr = queue.pop()
            if curr == shelters:
                break
            for dir in dirs:
                nxt = [tuple(p+d for p,d in zip(r, dir)) for r in curr]
                nxt = frozenset(n if n in path else r
                                for n,r in zip(nxt, curr))
                if nxt in dist:
                    continue
                queue.appendleft(nxt)
                dist[nxt] = dist[curr]+1
        total_score *= dist[curr]
    return total_score


