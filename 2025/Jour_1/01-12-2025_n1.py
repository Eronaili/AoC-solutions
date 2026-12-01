dial = 50

f = open("input.txt", "r")
c = f.read()

a = c.split("\n")
code=0

for mot in a:
    if mot != "":
        if mot[0] == "R":
            dial = (dial + int(mot[1:]))%100
            if dial == 0:
                code += 1
        elif mot[0] == "L":
            dial = (dial - int(mot[1:]))%100
            if dial == 0:
                code += 1


print(dial, code)