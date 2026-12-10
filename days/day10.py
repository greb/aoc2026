import collections
import heapq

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
                    score += dist[curr]
                    break
                nxt = [tuple(p+d for p,d in zip(curr,dir)) for dir in dirs]
                nxt = [n for n in nxt if n in path and n not in dist]
                for n in nxt:
                    queue.appendleft(n)
                    dist[n] = dist[curr] + 1
        total_score *= score
    return total_score


def part2(regions):
    total_score = 1
    for path, robots, shelters in regions:
        # distances from shelters needed for later heuristics
        dist = dict.fromkeys(shelters, 0)
        queue = collections.deque(shelters)
        while queue:
            curr = queue.popleft()
            nxt = [tuple(p+d for p,d in zip(curr,dir)) for dir in dirs]
            nxt = [n for n in nxt if n in path and n not in dist]
            for n in nxt:
                queue.appendleft(n)
                dist[n] = dist[curr] + 1


        queue = [(0,0,robots)]
        visited = {robots: 0}
        while queue:
            _, d, curr = heapq.heappop(queue)
            if curr == shelters:
                total_score *= d
                break
            for dir in dirs:
                nxt = [tuple(p+d for p,d in zip(r, dir)) for r in curr]
                nxt = frozenset(n if n in path else r
                                for n,r in zip(nxt, curr))
                nxt_dist = d + 1
                if nxt not in visited or visited[nxt] > nxt_dist:
                    h = max(dist[r] for r in nxt)
                    heapq.heappush(queue, (nxt_dist+h, nxt_dist, nxt))
                    visited[nxt] = nxt_dist
    return total_score
