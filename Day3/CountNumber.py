list = [10,-1,0,2,29,3,-8]

neg = 0
pos = 0

for i in list:
    if i >-1:
        pos+=1
    else:
        neg+=1

print("Total negative numbers are :",neg)
print("Total positive numbers are :",pos)