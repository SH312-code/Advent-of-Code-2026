squares = 0

with open("day3.txt", "r") as f:
    data = f.read()
    data = data.splitlines()
    for row in range(len(data)):
        data[row] = list(data[row])
        for col in range(len(data[row])):
            if(data[row][col] == "#"):
                for k in range(1,min(len(data) -row, len(data[row]) - col)):
                    print(row, col,k)
                    if data[row+k][col+k] == "#":
                        if data[row][col+k] == "#" and  data[row+k][col] == "#":
                            squares += 1
print(squares)
