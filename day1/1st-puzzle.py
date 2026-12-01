d = {}

with open("input.txt") as f:
    for j in f.readlines():
        i = int(j.strip())
        if i in d:
            d[i] += 1
        else:
            d[i] = 1

l = sorted(d.items(), key=lambda item: item[1], reverse=True)
print (l[0][0]*l[1][0]*l[2][0])
