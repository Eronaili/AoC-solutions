with open("2026/Jour_1/input.txt", "r") as f:
        content = f.read()

sp = content.split("\n")
sp.pop()
d={}

for i in range(len(sp)):
        d[sp[i]]=d.get(sp[i],0) + 1

#sorted(itterable (what we want to sort), key (sorting critera it's a function (ex: len if you want to sort with lenths)), reverse=True/False)
trois_moins_frequents = sorted(d.items(), key=lambda x: x[1])[:3] #structure: "lambda param: ce qui est return" ici on indique qu'on veut sort que les values de d

a=1
for ligne, occurrences in trois_moins_frequents:
    a*=int(ligne)
print("solution:",a)