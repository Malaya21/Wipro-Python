# sum of natural number from 1 to 10 =55
sum =0
for i in range(1,11):
    sum += i
else:
    print(f"Sum is {sum}")

# WAP To cal factorial of any number 5!=120
num = int(input("Enter a Number to find factorial:"))
fact = 1
if num >0:
    for n in range(2,num+1):
        fact *= n
    print(f"factorial is {fact}")
elif num==0:
    print(f"factorial is {fact}")
else:
    print("Sorry please check the number again")

# WAP to cal fibnocci series  0 1 1 2 3 5 8 13 

num1 = int(input('Enter the number of series you want to display:'))

pre=0
next =1
print(pre,end=" ")
for i in range(num1):
    print(next,end=" ")
    tmp = next
    next += pre
    pre = tmp
 
# WAP LCM, HCF,GCD


# WAP to Leap year

# WAP to find armstrong number
am_num = int(input("Enter a number to check the number for armstrong :"))
num3 = am_num
while num3 >0:
    num


# WAP to find palindrom number

palin_num = int(input('Enter a number to check is it palindrome or not:-'))
num2 = palin_num
sum = 0
while num2 >0:
    mod = num2%10
    sum = sum*10+mod
    num2 = num2//10
   
if sum == palin_num:
    print(f"The number {palin_num} is a palindrome number.")
elif palin_num <0:
    print(f'You have entered a negative number so please check the number.')
else:
    print(f"{palin_num} Not a palindrome number")

# WAP to find Prime Number
prime = int(input("Enter a number to check for Prime or not :"))
count=0
for i in range(2,prime//2+1):
    if prime%i == 0:
        count+=1
        break
if count==0:
    print("This is a prime number.")
else:
    print("This is not a prime number.")
