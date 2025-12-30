#find sum of adjucent

def findSum(num):
    arr=[]
    sum =0
    for i in range(num):
        arr.append(int(input(f'Enter {i+1} number : ')))
    for i in range(len(arr)-1):
        sum += arr[i+1]-arr[i]
    return sum
n = int(input('Enter the number want to input: '))
print(findSum(n))
    