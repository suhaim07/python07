n = [1,1,3,1,3,5,2,4,5,2,3,4,5,3,3,4,4,5]

for i in dict.fromkeys(n):
    print(f"{i} occured {n.count(i)} times")