#String functions in Python
str = " Hello, World! "
str2 = "python3"
str3 = "12345"
str4 = "Hello"
str5 = "Malaya sahoo"

print("Original string:", str)
#.isalpha() function checks if all characters in the string are alphabetic
print(str.isalnum())
#False, because of spaces and punctuation


print(str3.isdigit()) #True, because all characters are digits
print(str2.isdigit()) #False, because of alphabetic characters

print(str4.islower()) #False, because of uppercase 'H'
print(str3.islower()) #False, because of digits
print(str2.islower()) #True, all characters are lowercase
print(str4.isupper()) #False, because of lowercase letters
print(str5.istitle()) #True, because each word starts with an uppercase letter

print(str.startswith(" Hello")) #True, string starts with " Hello"
print(str.endswith("World! ")) #True, string ends with "World! "