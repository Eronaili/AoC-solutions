from ex1 import *

with open("2026/Jour_2/input.txt", "r") as f:
	input1=f.read()

input='r'+input1

d={}
for i in range(len(input)):
	d[input[i]]=d.get(input[i], 0) +1
print(d)

#pour maximiser la distance il faut mettre tous les r puis tous les v, puis les b, g, y, o
#on trie d dans cet ordre
dsort={}
sort=["r","v","b","g","y","o"]
#la boucle for est l'équivalent d'un dsort={cle:d[cle] for cle in sort} c'est mieux puisque c qu'une ligne
for element in sort:
	if element in d:
		dsort[element] = d[element]
print(dsort)

with open("2026/Jour_2/output.txt", "w") as output:
	for j in dsort.items():
		for i in range(j[1]):
			output.write(j[0])

with open("2026/Jour_2/output.txt", "r") as output:
	o = output.read()

#Ici je reprend le code de l'ex1 pour pouvoir calculer la distance parcouru (mais cette fois ci dans ouput)
dist=0
for i in range(1,len(o)):
	dist=dist+distance(o[i-1],o[i])
	
print(dist)