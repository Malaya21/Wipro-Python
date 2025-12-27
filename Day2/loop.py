# # for i in range (5):
# # 	print(i)


# # for i in range (1,11):
# # 	print(i*2)

 
# for i in range (1,11):
# 	print(i*2,"|",i*3,"|",i*4,"|",i*5,"|",i*6,"|",i*7,"|",i*8,"|",i*9,"|",i*10)

# print("---------------------------------------------------")
# for i in range (1,11):
# 	print(i*11,"|",i*12,"|",i*13,"|",i*14,"|",i*15,"|",i*16,"|",i*17,"|",i*18,"|",i*19,"|",i*20)


# my_list = [2,4,6,8,10]

# for i in my_list:
# 	print(i*i)

# linear search
# my_list = [12,34,56,78,90,11,23,45]
# num = int(input("Enter a number to search : "))
# found = False
# for i in my_list:
# 	if i == num:
# 		found = True
# 		break
# if found:
# 	print("Number found in the list")
# else:
# 	print("Number not found in the list")


# arr = [1,2,3,4,5,6]
# for i in range(1,6):
# 	arr[i-1]=arr[i]
# for i in range(0,6):
# 		print(arr[i])

# fruit_list1 = ['Apple', 'Berry', 'Cherry', 'Papaya' ]
# fruit_list2 = fruit_list1
# fruit_list3 = fruit_list1[:]
# fruit_list2[0] = 'Guava'
# fruit_list3[1] = 'Kiwi'

# sum = 0
# for ls in (fruit_list1, fruit_list2, fruit_list3):
# 	if ls[0] == 'Guava':
# 		sum += 1
# 	if ls[1] == 'Kiwi':
# 		sum += 20
# print(sum)


# myCart = [10,20,800,40,50]

# for i in myCart:
# 	if i > 500:
# 		break
# 	print("Item Price :",i)

# myCart = [10,20,800,40,50]

# for i in myCart:
# 	if i > 500:
# 		continue
# 	print("Item Price :",i)




# for i in range (1,6):
# 	if i == 3:
# 		continue
# 	print(i," ",6-i)


#zip() function we can take multiple range funcion
# for i,j in zip(range(1, 6), range(5, 0, -1)): 
# 	#i =3, j=3
# 	if i == 3 and j == 3: 
# 		continue 
# 	print(i, ' ', j)

# count =0
# for i in range(9):
# 	if i%2 == 0:
# 		print(i)
# 	else:
# 		print(i)
# 		count +=1
# print("count =", count)


# list =[1,2,3,4,5,6,7,8,9,10]
# sum=0 #sum=
# for x in list:#x=0

# 	sum=sum+x

# print("The Sum=",sum)
# x=0
# for x in "Malaya":
#     print(x)
# print("Last value of x:",x)
# name = "Malaya"
# res =""
# for i in name :
    
#     if i not in res:
#         res = res +i
    
    
# print("Result =",res)

name ="prashant"
i =0 #
for x in name : #
	if x == 'n':
		print("The character present at index no ",i," value =: ",x)
		break
	i=i+1 # update by one