class var:
    def __init__(self):
        print('This is the constructor')
        self.name = "Malaya"
        self.age = 21
        self.emp ='sahomalaya21@'
    def show(self):
        print(" ",self.name)
        print(" ",self.age)
        print(" ",self.emp)
obj = var()
obj.show()