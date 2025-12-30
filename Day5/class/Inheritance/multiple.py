class A:
    mark = 90
    def show(self):
        print('This is inside clsss A')
class B:
    name ="malaya"
    def show(self):
        print('Inside B class show function.')

class C(A,B):
    def Printing(self):
        print('This is inside C.',self.name,'And the mark is :',self.mark)
obj = C()

obj.show()
obj.show()
obj.display()
obj.Printing()
