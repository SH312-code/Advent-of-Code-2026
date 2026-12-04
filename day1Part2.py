values = dict()

with open("day1.txt", "r") as f:
    
    data = f.read()
    for line in data.splitlines():
        if line in values:
            values[line] += 1
        else:
            values[line] =1

values = sorted(values.items(), key=lambda x: x[1], reverse=True)
print(int(values[len(values)-1][0]) * int(values[len(values)-2][0]) * int(values[len(values)-3][0]))