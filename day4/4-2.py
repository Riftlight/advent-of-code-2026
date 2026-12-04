from datagetter import get_day

data = get_day(4).strip().replace("\n","")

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

instructions = len(determine_substring(data))

print(instructions)