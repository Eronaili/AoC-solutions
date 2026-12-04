with open("2026/Jour_3/input.txt", "r") as f:
    grille = f.read().splitlines()

tabcoor = [[x for x, c in enumerate(ligne) if c == "#"] for ligne in grille]

#Même chose que ex1 mais avec des enmuerates
total = 0
for j, cols in enumerate(tabcoor):
    for i, x1 in enumerate(cols):
        for x2 in cols[i+1:]:
            cote = x2 - x1
            if j + cote < len(tabcoor):
                bas = tabcoor[j + cote]
                if x1 in bas and x2 in bas:
                    total += 1

print(total)