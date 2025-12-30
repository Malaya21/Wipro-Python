# class Invar:
#     name ='Mahesh'
#     def __init__(self):
#         self.a = 20
    

# obj1 =Invar()
# obj2 =Invar()
# obj3 =Invar()

# obj1.a = 19
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# print(obj3.name)

class Invar:
    name ='Mahesh'
    def __init__(self):
        self.a = 20 # This is a instance variable
    def inst(self):
        self.roll =30 # THis is a mehtod level instance

    

obj1 =Invar()
obj1.a = 19
obj1.name = "Mahesh" # THis is a instance variablel which is out side of the class.
print(obj1.name)
print(obj1.a)
obj1.inst()
print(obj1.roll)
print(obj1.__dict__) # This show the data in form of dictionary

del obj1.roll
print(obj1.__dict__)