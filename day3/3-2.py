from datagetter import get_day

data: str = get_day(3)

lines: list[str] = data.strip().splitlines()
    
def h(c):
    return c == "#"

squares = set()

for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if h(char):
            horiz_lim, vert_lim = len(line)-(x+1),len(lines)-(y+1)
            lim = max(horiz_lim, vert_lim)
            for i in range(0, lim+1):
                for pos_x_dif in range(0, i):
                    pos_y_dif = i-pos_x_dif
                    if y-pos_x_dif < 0 or y+pos_y_dif-pos_x_dif < 0: continue
                    try:
                        tr, bl, br = lines[y-pos_x_dif][x+pos_y_dif], lines[y+pos_y_dif][x+pos_x_dif], lines[y+pos_y_dif-pos_x_dif][x+pos_x_dif+pos_y_dif]
                    except IndexError:
                        continue
                    if h(tr) and h(bl) and h(br):
                        squares.add(f"{y},{x}|{y-pos_x_dif},{x+pos_y_dif}|{y+pos_y_dif},{x+pos_x_dif}|{y+pos_y_dif-pos_x_dif},{x+pos_x_dif+pos_y_dif}")


print(f"squares: {len(squares)}")
