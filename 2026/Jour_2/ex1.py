with open("2026/Jour_2/input.txt", "r") as f:
	input1=f.read()

input='r'+input1
				
l=['r','o','y','g','b','v','r','o','y','g','b','v']

def distance(x,y):
	for i in range(6):
		if l[i] == x:
			for j in range(i+1,i+7):
				if l[j] == y:
					return j-i

print(distance('r','y'))

dist=0
for i in range(1,len(input)):
	dist=dist+distance(input[i-1],input[i])
	
print(dist)