palin_num = int(input('Enter a number to check is it palindrome or not:-'))
num2 = palin_num
sum = 0
while num2 !=0:
    mod = num2%10
    sum = sum*10+mod
    num2 = num2//10
   
if sum == palin_num:
    print(f"The number {palin_num} is a palindrome number.")
else:
    print(f"{palin_num} Not a palindrome number")