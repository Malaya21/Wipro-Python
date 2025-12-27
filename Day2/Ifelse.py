num = int(input("Enter a number : "))
if num>0:
    print("The number is positive")
if num ==0:
    print("Number is equal to zero")
if num<0:
    print("Number is negative number")


n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))
n3 = int(input("Enter third number : "))
n4 = int(input("Enter fourth number : "))
if n1>=n2 and n1>=n3 and n1>=n4:
    print("First number is the greatest",n1)
if n2>=n1 and n2>=n3 and n2>=n4:
    print("Second number is the greatest",n2)
if n3>=n1 and n3>=n2 and n3>=n4:
    print("Third number is the greatest",n3)
if n4>=n1 and n4>=n2 and n4>=n3:
    print("Fourth number is the greatest",n4)



age = int(input("Enter your age : "))
if age>=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")