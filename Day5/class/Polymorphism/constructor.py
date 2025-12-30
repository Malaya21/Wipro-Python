

class Demo:
    def __init__(self):
        print("No argument constructor")

    def __init__(self, a):
        print("One argument constructor")

Demo(10)
Demo() # This line showing the error because of the issue that python does not support overloading


# class Student:
#     def __init__(self, name=None, age=None):
#         if name is not None and age is not None:
#             print("Name:", name, "Age:", age)
#         elif name is not None:
#             print("Name:", name)
#         else:
#             print("No data provided")


# s1 = Student()
# s2 = Student("Rahul")
# s3 = Student("Rahul", 21)
