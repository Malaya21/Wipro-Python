#Anagrams
# str1 = "malaya"
# str2 = "aalaym"
# dic1 ={}
# dic2 ={}
# frq=

# for i in str1:
#     if i in str1:
#         dic1[i] +=1
#     else:
#         dic1[i]=1


# Count Substrings in a String:
# ○ Question: Write a program to count the number of occurrences of a
# substring in a given string.
# ○ Logic: Use loops to search for the substring and count occurrences.
# ○ Sample Input: "abababab" and "ab"
# ○ Expected Output: 4


# Method 2: Using loop
count = 0
string = "abababab"
substring = "ab"
for i in range(len(string) - len(substring) + 1):
    if string[i:i+len(substring)] == substring:
        count += 1
print("Using loop: ",count)


# Count Words in a String:
# ○ Question: Write a program to count the number of words in a string.
# ○ Logic: Use loops to count spaces and words.
# ○ Sample Input: "This is a sentence."
# ○ Expected Output: 4

# demo_str = "This is a demo str."
# count =1
# for i in demo_str:
#     if i == " ":
#         count +=1
# print("The number of variable are",count)

# Reverse Words in a String:
# ○ Question: Write a program to reverse the order of words in a string.
# ○ Logic: Split the string into words, reverse the order, and join them back
# together.
# ○ Sample Input: "Hello world"
# ○ Expected Output: "world Hello"

# string = "This is a demo string."
# str = string.split(" ")

# for i in range(0,len(str)//2):
#     tmp = str[i]
#     str[i] = str[len(str)-1-i]
#     str[len(str)-1-i] =tmp
# str = " ".join(str)
# print(str)

# ○ Question: Write a program to compress a string by replacing
# consecutive characters with their counts.
# ○ Logic: Use loops to count consecutive characters and create the
# compressed string.
# ○ Sample Input: "aaabbbcccc"
# ○ Expected Output: "a3b3c4"

str1 = 'aaaabbbcccddd'
list=[]
count=1
for i in range(0,len(str1)-1):
    if str1[i] == str1[i+1] :
        count+=1
    else:
        list.append(str1[i])
        list.append(str(count))
        count=1
list.append(str1[len(str1)-1])
list.append(str(count))
str2 = "".join(list)
print(str2)
          
