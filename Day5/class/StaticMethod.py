class StaticMethod:
    @staticmethod 
    def info(name,age):
        print(name,age)

obj = StaticMethod()
obj.info('Mahesh',21)
StaticMethod.info('Malaya',20) #By class name we can access the static method