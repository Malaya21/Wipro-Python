num = int(input("Enter the number to secure: "))

digits = list(str(num))
count = 0
checked = []

for i in digits:
    if i not in checked:
        if digits.count(i) > 1:
            count += 1
        checked.append(i)

if count == 0:
    print("The key is:", -1)
else:
    print("The secret key is:", count)
