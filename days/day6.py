import collections

def parse(inp):
    conns = collections.defaultdict(list)
    for line in inp.splitlines():
        node, nxts = line.split('-')
        nxts = [int(n) for n in nxts.split(',')]
        for n in nxts:
            conns[int(node)].append(n)
            conns[n].append(int(node))
    return conns


def part1(conns):
    corners = list(filter(lambda t: len(conns[t]) == 2, conns))
    unvisited = set(conns) - set(corners)
    queue = collections.deque(corners)
    while len(unvisited) > 1:
        curr = queue.popleft()
        for nxt in conns[curr]:
            if nxt in unvisited:
                unvisited.remove(nxt)
                queue.append(nxt)
    return unvisited.pop()

def part2(conns):
    refs = {
        1: (47,30),
        2: (29,59),
        3: (56,35),
    }

    def dist(node):
        dist = {node: 0}
        queue = collections.deque([node])
        while queue:
            curr = queue.popleft()
            for nxt in conns[curr]:
                if nxt in dist:
                    continue
                dist[nxt] = dist[curr]+1
                queue.append(nxt)
        return dist

    def triangulate(node):
        coords = None
        for ref, ((x,y),dist) in refs.items():
            d = dist[node]
            c = set()
            for dx in range(d+1):
                dy = d-dx
                c.add((x+dx, y+dy))
                c.add((x+dx, y-dy))
                c.add((x-dx, y+dy))
                c.add((x-dx, y-dy))
            if not coords:
                coords = c
            else:
                coords &= c
        return coords

    refs = {k: (v, dist(k)) for k, v in refs.items()}
    # At the beginning we have probably too few reference coordinates to find
    # the correct coordinate for the node 2026. In that case we iteratively
    # search for more valid reference coordinates until we have enough.
    while True:
        coords = triangulate(2026)
        if len(coords) == 1:
            break

        for node in conns:
            if node in refs:
                continue
            coords = triangulate(node)
            if len(coords) == 1:
                refs[node] = coords.pop(), dist(node)
                break
    return ','.join(map(str, coords.pop()))

