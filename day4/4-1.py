from datagetter import get_day

data = get_day(4)

"""
o??v???y
12345678

o: 1
v: 4
y: 8

l1: all conflict
    1 % 1 == 0 (1)
    4 % 1 == 0 (1)
    8 % 1 == 0 (1)
l2: v & y conflict
    1 % 2 == 1
    4 % 2 == 0
    8 % 2 == 0
l3: o & v conflict
    1 % 3 == 1
    4 % 3 == 1
    8 % 3 == 2
l4: v & y conflict
    1 % 4 == 1
    4 % 4 == 0 (4)
    8 % 4 == 0 (4)
l5: 
    1 % 5 == 1
    4 % 5 == 4
    8 % 5 == 3
    o?yv?

--------------------------------

??bg?v??
12345678

b: 3
g: 4
v: 6

l1: all conflict
    3 % 1 == 0 (1)
    4 % 1 == 0 (1)
    6 % 1 == 0 (1)
l2: g & v conflict
    3 % 2 == 1
    4 % 2 == 0 (2)
    6 % 2 == 0 (2)
l3: b & v conflict
    3 % 3 == 0 (3)
    4 % 3 == 1
    6 % 3 == 0 (3)
l4:
    3 % 4 == 3
    4 % 4 == 0 (4)
    6 % 4 == 2
    ?vbg
"""

def determine_substring(input: str):
    v = []
    for i, char in enumerate(input):
        if char != "?": v.append((i+1, char))

    for mod in range(1, len(input)+1):
        indices = {}
        worked = True
        for letter_pos in v:
            res = letter_pos[0] % mod
            if res in indices and indices[res] != letter_pos[1]:
                worked = False
                break
            indices[res] = letter_pos[1]
        if not worked: continue
        # every char was able to be set to an index, so now construct the functional string
        str_con = []
        for _ in range(0, mod):
            str_con.append("x")
        for key, letter in indices.items():
            str_con[key-1] = letter

        return "".join(str_con)
    raise RuntimeError(f"Completed modulus test loop without finding a match for {input}")

instructions = 0
for line in data.strip().splitlines():
    instructions += len(determine_substring(line))

print(instructions)