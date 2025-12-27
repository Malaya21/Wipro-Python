#Find notes 

amount = int(input("Enter the amount of notes you want to find: "))

print("Five hundred notes: ", amount//500)
print("Two hundred notes: ", (amount%500)//200)
print("One hundred notes: ", (amount%200)//100)
print("Fifty notes: ", (amount%100)//50)
print("Twenty notes: ", (amount%50)//20)
print("Ten notes: ", (amount%20)//10)
print("Five notes: ", (amount%10)//5)
print("Two notes: ", (amount%5)//2)

