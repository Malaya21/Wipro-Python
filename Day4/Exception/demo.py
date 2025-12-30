# try:
#     a = int(input("Enter first integer no: "))
#     b = int(input("Enter second integer no: "))
#     print(a / b)

# except (ZeroDivisionError, ValueError) as message:
#     print(message)

# else:
#     print("There is no error in try block")

# finally:
#     print("I am finally block, I always execute whether error occurs or not")


bank_bal = int(input('Enter the bank balance: '))

if bank_bal < 2000:
    raise Exception("Your account balance is below the accessing limit")
else:
    print("Your amount has been withdrawn")
