import collections

R,D,L,U = (1,0), (0,1), (-1,0), (0, -1)

dirs = {
    '|': {U,D},
    '-': {R,L},
    'F': {R,D},
    '7': {L,D},
    'L': {R,U},
    'J': {L,U},
    '.': {R,D,L,U},
    '#': {}
}

costs = {'.': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def dir_add(p0, p1):
    return tuple(a+b for a,b in zip(p0, p1))

def dir_sub(p0, p1):
    return tuple(a-b for a,b in zip(p0, p1))

def parse(inp):
    return {(x,y): {dir_add((x,y), dir) for dir in dirs[c]}
            for y,line in enumerate(inp.splitlines())
            for x,c in enumerate(line)}

def solve(grid, part2=False):
    prev = {}
    while prev != grid:
        prev = grid.copy()
        for p in grid:
            if len(grid[p]) == 2:
                continue

            grid[p] = {n for n in grid[p] if n in grid and p in grid[n]}
            done = {n for n in grid[p] if len(grid[n]) == 2}

            if len(done) == 2:
                grid[p] = done

            if part2 and len(done) == 1:
                a, (b,) = p, done
                while len(grid[b]) == 2:
                    a, (b,) = b, grid[b] - {a}
                grid[p] -= {b}

    tiles = {p: d for p in grid for d in dirs
               if dirs[d] == {dir_sub(n,p) for n in grid[p]}}
    return sum(costs[d] * (1 + x*1000 + y) for (x,y),d in tiles.items())

def part1(grid):
    return solve(grid)

def part2(grid):
    return solve(grid, True)
