n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))
n3 = int(input("Enter third number : "))

if n1>n2:
    if n1>n3:
        print("N1 is grater : ",n1)
    else:
        print("N3 is grater",n3)
else:
    if n2>n3:
        print("N2 is grater",n2)
    else:
        print("N3 is grater",n3)