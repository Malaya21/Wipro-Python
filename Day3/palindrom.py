
#1 st way
list = [10,20,30,20,10]

list2 = list[::-1]
if list == list2:
    print("palindrome")
else:
    print("not palindrome")

# 2nd way
List3 = [1,2,3,2,1 ]

for i in range (len(List3)//2):
    if List3[i] != List3[len(List3)-1-i]:
        print("not palindrome")
        break
else:
    print("palindrome")