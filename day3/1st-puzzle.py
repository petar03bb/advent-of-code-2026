count = 0

with open("input.txt", "r") as f:
    row = 0
    column = 0
    data = f.readlines()
    maxcol=len(data[0])
    maxrow = len(data)
    for i in data:
        print(1, i)
        row +=1
        column = 0
        for j in i:
            column += 1
            if j == "#":
                side = -1
                for k in i[column:]:
                    side+=1
                    if k == "#":
                        print(row, column, side)
                        if row+side < maxrow and column+side < maxcol:
                            print(data[row+side])
                            print(data[row+side][column-1], column-1)
                            print(data[row+side][column+side], column-1+side)
                            if data[row+side][column-1] == "#" and data[row+side][column+side] == "#":

                                count += 1

print(count)
                        
                    # if makes_a_square():

                    #count += 1


                
