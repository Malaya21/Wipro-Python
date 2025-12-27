# # 1. Find the Maximum and Minimum Elements:
# # Question: Write a function to find the maximum and minimum


# list = [20,30,12,5,78,99,4,1,67]
# max = list[0]
# min = list[0]
# for i in list:
#     if i>max:
#         max=i
#     if i<min:
#         min=i
# print("Maximum:",max)
# print("Minimum:",min)







# # 2. Find the Second Largest Element:
# list2 = [23,2,45,67,23,9,5,90]
# list2.sort(reverse=False)
# print(list2[1])

# # 3. Remove Duplicates from Unsorted Array:
# arr =["Malaya","Mahesh",10,20,10,"Mahesh"]
# arr2=[]
# for i in arr:
#     if i not in arr2:
#         arr2.append(i)
# print(arr2)

# 4. Find Missing Number in Array:
numArr = [1,4,3,2,6]

numArr.sort()
i =0
while i<len(numArr):
   tmp =numArr[i]+1
   if tmp == numArr[i+1]:
       i+=1
       continue
   else:
       print("The missing number is :",tmp+1)
       numArr.insert(i,tmp)
       break
    
print(numArr)