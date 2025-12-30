class A:
    def show(self):
        print('This is inside clsss A')
class B(A):
    def display(self):
        print('This is inside B')

        
obj = B()

obj.show()
obj.display()
