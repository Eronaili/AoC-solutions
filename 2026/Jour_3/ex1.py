with open("2026/Jour_3/input.txt", "r") as f:
    content = f.read()

csplit = content.split("\n")

tabcoor=[]
for j in range (len(csplit)):
    coor=[]
    for i in range(len(csplit[0])):
        if csplit[j][i] == "#":
            coor.append((i))
    tabcoor.append(coor)

""" première version ne détectant pas tous les carrés
squares=[]
total=0
for j in range(len(tabcoor)):
    for i in range(len(tabcoor[j])-1):
        coins=[[0,0],[0,0],[0,0],[0,0]]
        coins[0]=[j,tabcoor[j][i]]
        coins[1]=[j,tabcoor[j][i+1]]
        squarelength=coins[1][1]-coins[0][1]
        if j<len(tabcoor)-squarelength:
            isc2=False
            isc3=False
            for element in tabcoor[j+squarelength]:
                if element==coins[0][1]:
                    isc2=True
                elif element==coins[1][1]:
                    isc3=True
            if isc2 and isc3:
                squares.append(((i,j),squarelength))
                total+=1

print(squares,total)
"""

total=0
for j in range(len(tabcoor)):
    linej = tabcoor[j]
    for i in range(len(linej)):
        for k in range(i+1,len(linej)):
            x1=linej[i]
            x2=linej[k]
            cote=x2-x1
            if j+cote<len(tabcoor):
                if x1 in tabcoor[j+cote] and x2 in tabcoor[j+cote]:
                    total+=1

print(total)