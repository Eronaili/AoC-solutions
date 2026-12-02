f = open("2026/Jour_1/input.txt", "r")
content = f.read()
f.close()

sp = content.split("\n")
sp.pop()

d={}

for i in range(len(sp)):
   if sp[i] in d.keys():
        d[sp[i]]+=1
   else:
       d[sp[i]]=1

m1=float("inf")
m2=float("inf")
m3=float("inf")
v1=float("inf")
v2=float("inf")
v3=float("inf")
for item in d.items():
    if item[1] < m1:
        m2=m1
        m3=m2
        v2=v1
        v3=v2
        m1=item[1]
        v1=item[0]
    elif item[1] < m2:
        m3=m2
        v3=v2
        m2=item[1]
        v2=item[0]
    elif item[1] < m3:
        m3=item[1]
        v3=item[0]

print(m1, v1, m2, v2, m3, v3, "résultat:", int(v1)*int(v2)*int(v3))