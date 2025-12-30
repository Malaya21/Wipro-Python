i = 0
while i<=10:
    print("Hello World",i)
    i += 1


name = ""
while name !="Malaya":
    name = input("Enter your name:")
    print("Welcome ",name)



import sys

def sum(a,b):
        print(a+b)
def sub(a,b):
        print(a-b)
def mul(a,b):
        print(a*b)
def div(a,b):
        print(a//b)
while True:
    print('1 for sum,2 for sub,3 for mul,4 for division,0 for exit : ')
    num = int(input('Enter a number:'))
    a = int(input('Enter First number:'))
    b = int(input('Enter Second number:'))
   
    if num ==1:
        sum(a,b)
    if num ==2:
        sub(a,b)
    if num ==3:
        mul(a,b)
    if num ==4:
        div(a,b)
    if num ==0:
        sys.exit()
