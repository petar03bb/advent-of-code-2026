import sys

colors = "roygbv"
def printer(instructions, length):
    i = 0
    res = ""
    while len(res) < length:
        res+=instructions[i%len(instructions)]
        i+=1
    return res

def checker(expectation, reality):
    for i in range(len(expectation)):
        if expectation[i] != "?" and expectation[i] != reality[i] :
            return False
    return True

total = 0
file = sys.argv[1]
with open(file, "r") as f:
    for i in f.readlines():
        j = i.strip()
        for k in range(1, len(j)):
            pass


