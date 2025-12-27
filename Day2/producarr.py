arr = [1,2,3,4]
arr2=[]
for i in range(len(arr)):
    product = 1
    for j in range(len(arr)):
        if i != j:
          product =product *arr[j]
    arr2.append(product)
print(arr2)