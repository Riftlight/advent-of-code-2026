from datagetter import get_day

data: str = get_day(3)

# convert into 2d array
lines: list[str] = []
for line in data.splitlines():
    lines.append(line)
    
def h(c):
    return c == "#"

squares = 0

for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == "#":
            horiz_lim, vert_lim = len(line)-(x+1),len(lines)-(y+1)
            lim = min(horiz_lim, vert_lim)
            for i in range(1, lim+1):
                if h(line[x+i]) and h(lines[y+i][x]) and h(lines[y+i][x+i]): squares += 1

print(squares)
