class A:
    def show(self):
        print('This is inside clsss A')
class B(A):
    def display(self):
        print('This is inside B')

class C(B):
    def Printing(self):
        print('This is inside C.')
obj = C()

obj.show()
obj.display()
obj.Printing()
