# def hello():
#     print("Hello world!")

# hello()

# def sum(a,b):
#     print(a+b)
#     return 0
# sum(34,32)

# def add():
#     val1 = int(input("Enter first number:"))
#     val2 = int(input('Enter second number:'))
#     return val1+val2
# print('Addition done the result is :',add())
# def add():
#     val1 = int(input("Enter first number:"))
#     val2 = int(input('Enter second number:'))
#     sum = val1+val2
#     min = val1-val2
#     mul = val2*val1
#     div = val1 /val2
#     return sum,min,mul,div
# print('Addition done the result is :',add())

# keyword argument
# def name(first,last):
#     print(first)
#     print(last)
# name(last ='Sahoo',first= 'Malaya')
# def name(first,last):
#     print(first)
#     print(last)
# first=input("Enter first name ")
# last=input("Enter last name ")

# name(last ,first )

# def greet(name="Guest"):
#     print(f"Hello, {name}!")

# greet()
# greet("Alice")

# def add_numbers(*args):
#     total = sum(args)
#     print(f"Sum of {args} is {total}")
#     return total

# add_numbers(1, 2, 3)
# add_numbers(5, 10, 15, 20)
# add_numbers(100)


# def f(i,val = []):
#     val.append(i)
#     print(val)

# f(1)
# f(2)
# f(3)

# def f(i, val=None):
#     if val is None:
#         val = []
#     val.append(i)
#     print(val)

# f(1)
# f(2)
# f(3)


# data = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]

# def fun(m):
#     v = m[0][0]
#     for row in m:
#         for element in row:
#             if v < element:
#                 v = element
#     return v

# print(fun(data[0])) # Data = [[1, 2], [3, 4]]

# fruit = {}

# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1

# addone('Apple')
# addone('Banana')
# addone('apple')

# print(len(fruit))


# Nested function

# def outer():
#     def inner():
#         print("Inner function")
#     inner()
#     print("Outer function")
# outer()

# Lamda function it is an anonymous function
# add = lambda a,b: a+b
# print(add(2,3))

lam = lambda a,b: a + b 


