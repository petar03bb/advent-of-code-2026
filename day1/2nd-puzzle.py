d = {}

with open("input.txt") as f:
    for i in f.readlines():
        j = int(i)
        if j in d:
            d[j]+=1
        else:
            d[j] = 1

l = sorted(d.items(), key = lambda item : item[1])

print(l[0][0] * l[1][0] * l[2][0])
