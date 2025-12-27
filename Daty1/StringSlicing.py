#String slicing in Python
my_string = "Hello, World!"

#Slicing from index 0 to 5 (not including 5)
sliced_string = my_string[0:5]
print("Sliced string:", sliced_string)
print("Original string:", my_string)
print("Negative slicing:", my_string[-4:])

print("Incremental slicing:", my_string[0:13:2])



DemoString = " The quick brown fox jumps over the lazy dog."
print("Demo String:", DemoString)
print("Length of the string:", len(DemoString))
print("Slicing from index 10 to 25:", DemoString[10:25])
print("Slicing with step 3:", DemoString[0:26:3])
print("Slicing with negative indices:", DemoString[-9:-1])
print("Negative indexing:", DemoString[:-1])
print(DemoString[-1:-4])#No output as the start index is greater than the end index