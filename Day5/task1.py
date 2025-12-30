num = input("Enter the digit want to encode: ")
rep = int(input("Enter the repetition want to have: "))

count = 0

for i in num:
    if num.count(i) == rep:
        print("The value is:", i)
        count += 1
        break

if count == 0:
    print("The repetition is not right.")
