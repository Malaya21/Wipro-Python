# class Math:
#     def add(self,a=10):
#         print(a)
#     def add(self,a=90,b=60):
#         print(a,b)
#     def add(self,a=3,b=4,c=7):
#         print(a+b+c)
# obj = Math()

# obj.add(10,20,30)
# obj.add(10,20)
# obj.add(10)


class Arithmatic:
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None:
            print(a + b)
        elif a is not None and b is not None and c is not None:
            print(a + b + c)
        else:
            print("enter atleast two argument")


obj = Arithmatic()
obj.add(10)
obj.add(10, 20)
obj.add(1, 2, 3)
