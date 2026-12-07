from __future__ import annotations
from datagetter import get_day
from math import sqrt

data: str = get_day(6)

entries: dict[int, Entry] = {}

class Entry:
    def __init__(self, number: int, connectors: set[Entry]|None = None):
        self.number = number
        self.connectors = connectors if connectors is not None else set() # i cant do a normal default value for this because this horrid language makes all set() defaults share memory

    def __eq__(self, other):
        return self.number == other.number
    def __hash__(self):
        return hash((self.number))
    def __str__(self):
        cons_list = ""
        for ent in self.connectors:
            cons_list += str(ent.number) + ","
        cons_list = cons_list[:-1]

        return f"{self.number}---{cons_list}"
    def __repr__(self):
        return self.__str__()

    def add(self, connector: Entry|set[Entry]):
        if type(connector) == set:
            for ent in connector:
                self.connectors.add(ent)
            return
        self.connectors.add(connector) # type: ignore

def print_arr(a):
    for row in a:
        for k, ent in enumerate(row):
            print(f"{ent.number if ent is not None else 0}{"_"*(4-len(str(ent.number if ent is not None else 0)))}{", " if k != len(row)-1 else ""}", end='')
        print()

def fill_edges(a: list[list[Entry]], entries: dict[int, Entry], corner: int): # only fills right and bottom edges
    br = list(e for e in entries.values() if len(e.connectors) == 2)[corner]
    a[-1][-1] = br

    used = set()
    sec_gen = br.connectors.copy()

    sec_l = sec_gen.pop() 
    a[-1][-2] = sec_l
    last = sec_l
    used.add(sec_l.number)

    for x in range(-3, -side_length, -1):
        filt = filter(lambda e: len(e.connectors) == 3 and e.number not in used, last.connectors)
        this = next(filt);
        last = a[-1][x] = this
        used.add(this.number)
    a[-1][0] = next(e for e in last.connectors if len(e.connectors) == 2)

    sec_u = sec_gen.pop()
    a[-2][-1] = sec_u
    last = sec_u
    used.add(sec_u.number)
    for y in range(-3, -side_length, -1):
        filt = filter(lambda e: len(e.connectors) == 3 and e.number not in used, last.connectors)
        this = next(filt);
        last = a[y][-1] = this
        used.add(this.number)
    a[0][-1] = next(e for e in last.connectors if len(e.connectors) == 2)

def fill_for_index(x: int, y: int, a: list[list[Entry]]):
    below, right = a[y+1][x], a[y][x+1]
    if below is None or below.number == 0:
        below = fill_for_index(x, y+1, a)
    if right is None or right.number == 0:
        right = fill_for_index(x+1, y, a)

    assert(len(below.connectors.intersection(right.connectors)) == 2)
    a[y][x] = next(filter(lambda e: e.number != a[y+1][x+1].number, below.connectors.intersection(right.connectors)))
    return a[y][x]
    

if __name__ == "__main__":
    for line in data.splitlines():
        start, rest = line.split("-")
        start = int(start)

        if start not in entries:
            entries[start] = Entry(start) # will add its connectors at end of func

        con_to_start = set()
        con_to_start.add(entries[start])

        ents = set()
        for n in rest.split(","):
            n = int(n)
            if n in entries:
                entries[n].add(con_to_start.copy())
                ents.add(entries[n])
                continue
            entries[n] = Entry(n, con_to_start.copy())
            ents.add(entries[n])


        entries[start].add(ents)

    side_length = int(sqrt(len(entries)))

    g: list[list[Entry]] = []
    for _ in range(0, side_length):
        r = []
        for _ in range(0, side_length):
            r.append(None)
        g.append(r)

    req1, req2, req3 = (47,30), (29,59), (56, 35)
    cart1, cart2, cart3 = (0,0), (0,0), (0,0)
    for i in range(0, 4):
        fill_edges(g, entries, i)
        fill_for_index(0, 0, g)
        for y, r in enumerate(g):
            for x, c in enumerate(r):
                if c.number == 1:
                    cart1 = (x,side_length - y - 1)
                elif c.number == 2:
                    cart2 = (x,side_length - y - 1)
                elif c.number == 3:
                    cart3 = (x,side_length - y - 1)

        diff1 = (req1[0] - cart1[0], req1[1] - cart1[1])
        diff2 = (req2[0] - cart2[0], req2[1] - cart2[1])
        diff3 = (req3[0] - cart3[0], req3[1] - cart3[1])
        if not (diff1 == diff2 == diff3):
            # clear the grid
            g: list[list[Entry]] = []
            for _ in range(0, side_length):
                r = []
                for _ in range(0, side_length):
                    r.append(None)
                g.append(r)
            continue

        # we have found the correct orientation, now go through and apply the transformation where 2026 is found
        for y, r in enumerate(g):
            for x, c in enumerate(r):
                if c.number == 2026:
                    print(f"2026 at {x+diff1[0]}, {(side_length-y-1)+diff1[1]}")
        break