n = int(input("Enter the range want to see: "))
m = int(input("Enter the number want to devide: "))

def sum(n,m):
    sum = 0
    diff = 0
    for i in range(1,n+1):
        if i%m == 0:
           diff += i
        else:
            sum += i
    return diff - sum

    

print("The sum of the number is:",sum(n,m))

