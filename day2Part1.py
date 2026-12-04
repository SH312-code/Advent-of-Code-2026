dist = 0
count = 0
with open("day2.txt", "r") as f:
    data = list(f.read())
    old_val = 0
    chnage = 0
    for i in data:
        if(i == "r"): 
            change = 6 -old_val
            old_val = 6
        if(i == "o"): 
            change = 1 -old_val
            old_val = 1
        if(i == "y"): 
            change = 2 -old_val
            old_val = 2
        if(i == "g"): 
            change = 3 -old_val
            old_val = 3
        if(i == "b"): 
            change = 4 -old_val
            old_val = 4
        if(i == "v"): 
            change = 5 -old_val
            old_val = 5
        if change <= 0:
            change += 6
        dist += change

print(dist)
