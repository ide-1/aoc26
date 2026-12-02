with open("input.txt") as file:
    input = file.read()
    #input = input.splitlines()
input = list(input)
input.pop()

road = [x for x in  list('roygbv')*8000]

distance = 0
j = 1

dicsort = {
    'r': 0,
    'v': 1,
    'b': 2,
    'g': 3,
    'y': 4,
    'o': 5
}

input = sorted(input, key= lambda index : dicsort[index])

print(input)
for i in input:
    #print (road[j:])
    #print("i = ",i)
    n = road[j:].index(i) +1
    distance = distance + n 
    #print(distance)
    #print(j)
    #print(n)
    j = j + n 
print(distance)



