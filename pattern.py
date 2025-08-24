limit = 5

for i in range(1,limit + 1):
    print("*".join([str(i)] * i))

for j in range(limit-1,0,-1):
    print("*".join([str(j)] * j))