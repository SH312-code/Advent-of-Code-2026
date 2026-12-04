squares = set()
possible_squares = set()
with open("day3.txt", "r") as f:
    data = f.read()
    data = data.splitlines()
    for row in range(len(data)):
        data[row] = list(data[row])
        for col in range(len(data[row])):
            if(data[row][col] == "#"):
                possible_squares.add((row, col))

for i in range(len(possible_squares)):
    for j in range(len(possible_squares)):
        if i != j:
            x1, y1 = list(possible_squares)[i]
            x2, y2 = list(possible_squares)[j]
            dx = x2 - x1
            dy = y2 - y1
            p1 = (x1 -dy, y1 + dx)
            p2 = (x2 - dy, y2 + dx)
            if (p1 in possible_squares and p2 in possible_squares):
                squares.add(frozenset({(x1, y1), (x2, y2), p1, p2}))
            p1 = (x1 + dy, y1 - dx)
            p2 = (x2 + dy, y2 - dx)
            if (p1 in possible_squares and p2 in possible_squares):
                squares.add(frozenset({(x1, y1), (x2, y2), p1, p2}))
print(len(squares))
