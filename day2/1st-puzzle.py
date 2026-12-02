waypoints = "".join("roygbv")
cur = "r"

with open("input.txt") as f:
    s = f.read()
    count = 0
    for i in s:
        if i not in waypoints:
            continue
        c1 = waypoints.index(cur) + 1
        c2 = waypoints.index(i.strip()) + 1
        if c2 > c1:
            count += c2-c1
        else:
            count += 6 - (c1-c2)
        cur = i.strip()

print(count)
