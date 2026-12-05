from datagetter import get_day
import re

data: str = get_day(5)

def append(current, n):
    if current == 0: return n
    return int(str(current)+str(n))

def multiply(current, n):
    return current*n

def divide(current, n):
    return current//n

def replace(current, a, b):
    return int(str(current).replace(a, b))

def octal(current: int):
    return int(oct(current)[2:])

def bksp(current):
    if current == 0 or current < 10: return 0
    return int(str(current)[:-1])

def interpret(instruction: str, current: int) -> int:
    instruction = instruction[1:-1] # remove brackets

    if re.match("^[0-9]$", instruction):
        return append(current, int(instruction))
    if instruction[0] == "*":
        return multiply(current, int(instruction[1:]))
    if instruction[0] == "/":
        return divide(current, int(instruction[1:]))
    if re.match("[0-9]\\->[0-9]", instruction):
        return replace(current, instruction[0], instruction[3])
    if instruction == "oct":
        return octal(current)
    if instruction == "bksp":
        return bksp(current)
    raise RuntimeError(f"Couldn't interpret: {instruction}")

possibles = {}
def addPoss(n):
    if n in possibles: return False
    possibles[n] = False
    return True

if __name__ == "__main__":
    instructions = data.split(" ")

    for first in instructions:
        start = interpret(first, 0)
        addPoss(start)
        for second in instructions:
            current = interpret(second, start)
            addPoss(current)
            for third in instructions:
                addPoss(interpret(third, current))
    
    while True:
        changed = False
        for num, retried in possibles.copy().items():
            if not retried:
                for next in instructions:
                    value = interpret(next, num)
                    if value > 9999: continue
                    if addPoss(value): changed = True
                possibles[num] = True


        if not changed: break

    sum = 0
    for n in possibles:
        sum += n

    print(sum)

