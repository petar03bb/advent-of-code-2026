import sys
count = 0

file = sys.argv[1]
with open(file, "r") as f:
    row = 0
    column = 0
    data = f.readlines()
    maxcol=len(data[0])
    maxrow = len(data)
    for i in data:
        row +=1
        column = 0
        for j in i:
            column += 1
            if j == "#":
                offset = -row
                for k in data[:row-1]:
                    side = -1
                    offset += 1
                    for l in k[column:]:
                        side+=1
                        if l == "#":
                            side2 = abs(offset)
                            if row+side < maxrow and column+side+side2 < maxcol:
                                if data[row+side][column-1+side2] == "#" and data[row+side-side2][column+side+side2] == "#":
                                    count += 1

count2 = 0

with open("input8.txt", "r") as f:
    row = 0
    column = 0
    data = f.readlines()
    maxcol=len(data[0])
    maxrow = len(data)
    for i in data:
        row +=1
        column = 0
        for j in i:
            column += 1
            if j == "#":
                side = -1
                for k in i[column:]:
                    side+=1
                    if k == "#":
                        if row+side < maxrow and column+side < maxcol:
                            if data[row+side][column-1] == "#" and data[row+side][column+    side] == "#":
                                count2 += 1
print(count+count2)
