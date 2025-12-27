# List is a collection of items that can be of any data type, including strings, integers, floats, etc.

demoList = ['Mango', 'Orange', 'Grapes',10,20.5,True,'Banana']

print(demoList)
# print(demoList[2:4]) #Grapes,10
# print(demoList[-3]) #True
# print(demoList[:3]) #Mango,Orange,Grapes
# print(demoList[::2]) #Mango,Grapes,20.5,Banana
# print(demoList[::-1]) #Banana,True,20.5,10,Grapes,Orange,Mango

# Modifying List items
# demoList[1] = 'Pineapple'
# print(demoList)

#append() - to add an item to the end of the list
# demoList.append('Pineapple')

# insert() - to add an item at a specific index
# demoList.insert(2,'Pineapple')

# remove() - to remove an item from the list
# demoList.remove('Grapes')

# copy() - to create a copy of the list
# newList = demoList.copy()
# print(newList)


# twoDimList = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(twoDimList[1][2]) #6
# print(twoDimList[0]) #[1,2,3]
# print(twoDimList[2][0]) #7
# print(twoDimList[::2]) #[[1,2,3],[7,8,9]]
# print(twoDimList[::-1]) #[[7,8,9],[4,5,6],[1,2,3]]
# print(twoDimList[1][::2]) #[4,6]

#Multiplying Lists
# print(demoList * 2)
# Concatenating Lists
print(demoList + ['Pineapple', 'Kiwi'])
del demoList[3]
print(demoList)

del demoList
# print(demoList) #This will raise an error as the list is deleted

#.clear() - to clear all items from the list
# demoList.clear()
# print(demoList) #This will print an empty list []

# str = "Hello, World!"
# charList = list(str)
# print(charList) #This will convert the string into a list of characters

#split() - to split a string into a list based on a delimiter
# fruits = "Mango,Orange,Grapes,Banana"
# fruitList = fruits.split(',')
# print(fruitList) #This will split the string into a list of fruits
#.sort() - to sort the list in ascending order
#default behavior is ascending order must use reverse=True for descending order and .sort() method modifies the original list must contain homogeneous data types
# numList = [5, 2, 9, 1, 5, 6]
# numList.sort()
# numList.sort(reverse=True) #This will sort the list in descending order
# print(numList) #This will print the sorted list [1, 2, 5, 5, 6, 9]

#Aliasing 
mylist = ['A', 'B', 'C']
yourlist = mylist
print(id(mylist)) #Prints the memory address of mylist
print(id(yourlist)) #Prints the memory address of yourlist which is same as
yourlist[0] = 'Z'
print(mylist) #This will print ['Z', 'B', 'C'] because both variables point to the same list in memory