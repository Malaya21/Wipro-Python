# mydic= {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
#     , "age": 40
#     , "city": "Boston"
# }

# # print(mydic)
# # print(mydic["name"])  # Accessing value by key
# # mydic["age"] = 35  # Modifying value
# # print(mydic)
# # mydic["country"] = "USA"  # Adding new key-value pair
# # print(mydic)
# # del mydic["city"]  # Deleting key-value pair
# # print(mydic)

# # Looping through dictionary
# # for key in mydic:
# #     print(key, ":", mydic[key])
# # # Getting all keys and values
# # print(mydic.keys())
# # print(mydic.values())
# # print(mydic.items())
# # # for x in mydic.values():
# # #     print(x)
# # for x,y in mydic.items():
# #     print(x,y)

# # for x,y in range(5):
# #     print(x,y)

# # print(mydic.popitem())  # Removes and returns an arbitrary key-value pair
# # print(mydic)
# # print(mydic.clear())  # Clears the dictionary
# # print(mydic)
# print(mydic.pop('age'))  # Removes the specified key and returns its value
# print(mydic)

# # mydic.clear()  # Clears the dictionary
# # print(mydic)

# # mydic2 = mydic.copy()  # Creates a shallow copy of the dictionary
# # print(mydic2)

# a = {(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])

# a = {'a' : 1, 'b' : 2, 'c' :3}
# print (a['a', 'b'])

# # arr = {}
# # arr[1] = 1
# # arr['1'] = 2
# # arr[1.1] = 2 # In Python, 1 and 1.0 are considered the same key in a dictionary 
# # # but if we try to add any other float value 1.1 it will be considered a different key
# # print(arr)
# # sum = 0
# # for k in arr:
# #  sum += arr[k]
# # print(sum)


# my_dict = {}
# my_dict[(1,2,4)] = 8
# my_dict[(4,2,1)] = 10
# my_dict[ (1,2)] = 12
# sum = 0
# for k in my_dict: # k var by default access key
#  sum += my_dict[k]
# print (sum)
# print(my_dict)

# box = {}
# jars = {}
# crates = {}
# box['biscuit' ] = 1
# box['cake' ] = 3
# jars['jam' ] = 4
# crates['box' ] = box
# crates['jars' ] = jars
# # print(len(crates['box']))
# dict = {'c' : 97, 'd': 96, 'b': 98}

# for _ in sorted(dict):
#  print (dict[_])

# rec = {"Name" : "Python", "Age":"20"}
# r = rec.copy()
# print(id(r) == id(rec))

rec = {"Name" : "Python", "Age": "20", "Addr" : "NJ", "Country" : "USA"}
id1 = id(rec)
del rec
rec = {"Name" : "Python", "Age" : "20", "Addr" : "NJ", "Country" : "USA"}
id2= id(rec)
print(id1)
print(id2)
print(id1 == id2)
