# #set is a collection which is unordered , unindexed and unmutable . it is represented by {}
# #it does not allow duplicate values
# set = {1,2,3,4,5,"Mahesh",6,7,8,9,1,2,3}
# print(set)
# #add() method is used to add single element to a set
# set.add('Mohan')
# print(set)

# set.update([10,11,12])
# print(set)

# set.remove(12)#removes the specified element from the set but if the element is not found it raises a KeyError
# print(set)
# set.discard(11)#removes the specified element from the set but if the element is not found it does not raise any error
# print(set)



# set.pop()#removes and returns an arbitrary element from the set
# #Union of two sets
# set1={1,2,3,4}
# set2={5,6,7,8}
# set3=set1.union(set2)
# print(set3)

#Intersection of two sets
# set4={1,2,3,4,5}
# set5={4,5,6,7,8}
# set6=set4.intersection(set5)
# print(set6)

#Difference of two sets
set7={1,2,3,4,5}
set8={4,5,6,7,8}
print(set7.difference(set8))
print(set8.difference(set7))