# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     result = a / b
#     print("Result:", result)

# except ZeroDivisionError as msg:
#     print("Error: Cannot divide by zero",msg)

# except ValueError as msg:
#     print("Error: Please enter valid integers",msg)


# except ArithmeticError as msg:
#     print("Arithmetic error occurred",msg)

# else:
#     print("Calculation successful")

# finally:
#     print("Program execution completed")

#Multiple exception

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except (ZeroDivisionError, ValueError,ArithmeticError,FileNotFoundError):
    print("Error: Invalid input or division by zero")
except:
    print('This is the default exception.')
else:
    print('Working fine ThankYou for using.')
finally:
    print("Program finished")

# default except block must be presenting at the last else it will showing error



try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    try:
        result = a / b
        print("Result:", result)

    except ZeroDivisionError:
        print("Inner catch: Division by zero")

except ValueError:
    print("Outer catch: Invalid input")

finally:
    print("Execution completed")
