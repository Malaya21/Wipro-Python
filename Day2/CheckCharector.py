char = ord(int(input("Enter a character: ")))
#ord function is used to convert character to its ASCII value
if char>=65 and char<=90:
    print("The character is an uppercase letter")
elif char>=97 and char<=122:
    print("The character is a lowercase letter")
elif char>=48 and char<=57:
    print("The character is a digit")
else:
    print("The character is a special character")