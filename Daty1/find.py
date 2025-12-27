random_str = "This is a sample string for testing."

print(random_str.find("sample"))  # Output: 10
print(random_str.find("notfound"))  # Output: -1
print(random_str.find("is"))  # Output: 2 
print(random_str.find("is", 3))  # Output: 5 
print(random_str.find("t", 10, 20))  # Output: 15
print(random_str.find("z"))  # Output: -1