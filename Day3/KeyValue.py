# Count Frequency of Elements in a List using a Dictionary:
# ○ Question: Write a function to count the frequency of elements in a list
# using a dictionary.
# ○ Logic: Iterate through the list and use a dictionary to store counts.
# ○ Sample Input: 
# ○ Expected Output: {"1": 1, "2": 2, "3": 2, "4": 1, "5": 1}

list = [1, 2, 2, 3, 4, 3, 5]
dict = {}
for i in list:
    count = 0
    for j in list:
        if i == j:
            count +=1
            dict[str(i)] = count
        
    

print(dict)

list = [1,2,2,2,3,4,3,2,1,1,1,5]
freq = {}
 
for i in list:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
 
print(freq)

