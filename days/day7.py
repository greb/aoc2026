import math

coord = lambda x: tuple(int(v) for v in x.split(','))

def parse_instr(line):
    match line.split():
        case a,_,_,c:
            x,y = coord(c)
            return {'_x':x,'_y':y, a:1}
        case a,_,c,_,b:
            x,y = coord(c)
            return {'_x':x,'_y':y, a:1,b:-1}
        case a,_,_,b,_,c:
            return {'_x':0,'_y':0, a:2,b:-1,c:-1}

def parse(inp):
    eqs = [parse_instr(line) for line in inp.splitlines()]
    rows = dict()
    for row in eqs:
        col = next(c for c in row if c[0] != '_' and row[c])
        c = row[col]
        for x in row: row[x] /= c
        for elim in eqs:
            if elim == row:
                continue
            if col not in elim:
                continue
            c = elim[col]
            for x in row:
                if x not in elim: elim[x] = 0
                elim[x] -= row[x] * c
        rows[col] = row
    return rows

def result(r):
    return f'{int(r['_x'])},{int(r['_y'])}'

def part1(rows):
    return result(rows['SHOVEL'])

def part2(rows):
    return result(rows['X'])
