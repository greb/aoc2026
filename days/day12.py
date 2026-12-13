import functools
import heapq
import collections

DIRS = R, D, L, U = [(1,0),(0,1),(-1,0),(0,-1)]
FLIP = {R: L, D: U, L: R, U: D}

def parse_grid(grid, ofs):
    # offset to locate doors easier
    return {(x-ofs,y-ofs): ch
            for y,line in enumerate(grid)
            for x,ch in enumerate(line) if ch != '#'}

def move(pos, dir):
    return tuple(p+d for p,d in zip(pos, dir))

def parse(inp):
    recs, muns = dict(), dict()
    for room in inp.split('\n\n\n'):
        name, rec, mun = room.split('\n\n')
        name = name[6]
        rec = rec.splitlines()
        mun = mun.splitlines()

        ofs = len(rec[0]) // 2
        recs[name] = parse_grid(rec, ofs)
        muns[name] = parse_grid(mun, ofs)

    return ofs, recs, muns

def part1(rooms):
    ofs, recs, muns = rooms
    doors = ({(x,y): (x*ofs, y*ofs) for x,y in DIRS})
    mun_costs = {d: {e: 1 for e in DIRS if e != d} for d in DIRS}

    @functools.cache
    def solve(room, depth):
        grid = recs[room] if depth else muns[room]
        found = collections.defaultdict(dict)
        for door in DIRS:
            dist = dict()
            queue = collections.deque([(0, door, doors[door])])

            while queue:
                cost, dir, pos = queue.pop()
                if (pos, dir) in dist:
                    continue
                dist[pos, dir] = cost

                if pos not in grid:
                    continue
                costs = solve(grid[pos], depth-1) if depth else mun_costs
                for egress, c in costs[dir].items():
                    nxt_pos = move(pos, egress)
                    queue.appendleft((cost+c, FLIP[egress], nxt_pos))

            for egress, pos in doors.items():
                pos = move(pos, egress)
                cost = dist.get((pos, FLIP[egress]))
                if cost:
                    found[door][egress] = cost
        return found

    return solve('T', 9)[L][R] - 1
