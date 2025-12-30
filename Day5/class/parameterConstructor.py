class ParaConst:
    def __init__(self):
        print('Hello world')
    def __init__(self,Name,age,roll):
        print('Parameter constructor : ')
        self.Name = Name
        self.age = age
        self.roll = roll
    
    def show(self):
        print(self.roll)
        print(self.Name)
        print('',self.age)
obj = ParaConst('Malaya',21,20)

obj.show()