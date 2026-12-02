waypoints = "roygbv"
prev = "r"
counts = { "r" : 0, "v" : 0, "b" : 0, "g" : 0, "y" : 0, "o" : 0}
with open("input.txt") as f:
    s = f.read().strip()
    for i in s:
        counts[i] += 1

print(counts)
result = 0
for i, j in counts.items():
    if j != 0:
        c1 = waypoints.index(prev) + 1
        c2 = waypoints.index(i) + 1
        if c2 > c1:
            result += c2-c1
        else:
            result += 6 - (c1-c2)
        result += 6*(j-1)
        prev = i

print (result)
#6337 for petlja je malo netocna
