count = 0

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
                            if data[row+side][column-1] == "#" and data[row+side][column+side] == "#":

                                count += 1

print(count)
