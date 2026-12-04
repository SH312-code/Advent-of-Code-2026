values = dict()

with open("day1.txt", "r") as f:
    
    data = f.read()
    for line in data.splitlines():
        if line in values:
            values[line] += 1
        else:
            values[line] =1

values = sorted(values.items(), key=lambda x: x[1], reverse=True)
print(int(values[0][0]) * int(values[1][0]) * int(values[2][0]))