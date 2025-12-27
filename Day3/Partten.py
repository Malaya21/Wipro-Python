# n = int(input("Enter a number:"))
# for i in range (1,n+1):
#     for j in range(1,n+1):
#         print(i,end=' ')
#     print()

# num = int(input("Enter a number:"))
# for i in range (1,num+1):
#     for j in range(1,num+1):
#         print(chr(64+i),end=' ')
#     print()

# num1 = int(input("Enter a number:"))
# for i in range (1,num1+1):
#     for j in range(1,num1+1):
#         print(num1+1-i,end=' ')
#     print()
# num1 = int(input("Enter a number:"))
# for i in range (1,num1+1):
#     for j in range(1,num1+2-i):
#         print(num1+1-i,end=' ')
#     print()
# num1 = int(input("Enter a number:"))
# for i in range (1,num1+1):
#     for j in range(1,1+i):
#         print("*",end=' ')
#     print()
# num1 = int(input("Enter a number:"))
# for i in range (1,num1+1):
#     for j in range(1,1+i):
#         print(chr(64+i),end=' ')
#     print()






# num1 = int(input("Enter a number:"))
# for i in range (1,num1+1):
#     for j in range(1,1+i):
#         print(chr(64+j),end=' ')
#     print()

# n=int(input("Enter the number of rows: ")) #n=5
# for i in range(1,n+1):
#  for j in range(1,n+2-i):
#   print(chr(65+n-i),end=" ")
# print()

#i=1


# n=int(input ("Enter the number of rows:"))
# for i in range(1,n+1):
#    print(" "*(n-i),end=" ")
#    for j in range(1, i+1):#3
#      print("*",end=" ")
# print()

# n=int(input("Enter the number of rows: "))
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1, i+1):
#         print(chr(64+j),end=" ")
#     print()
 
# n=int(input("Enter the number of rows: "))
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i):
#         print(i-j,end=" ")
#     for k in range(0,i):
#         print(k,end=" ")
#     print()

n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1, i+1):
        print(i,end=" ")
    print()