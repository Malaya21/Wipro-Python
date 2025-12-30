class Principal:
    def role(self):
        print("I am managing all activity of college")


class Dean:
    def role(self):
        print("Dean = I am decision taking person")


class Hod:
    def role(self):
        print("Hod = I have responsibility of Teachers and Students")


class Faculty:
    def role(self):
        print("Faculty = I have to complete syllabus successfully")

def fun(obj):
    obj.role()
campus = [Faculty(),Hod(),Principal(),Dean()]
print(campus)
for obj in campus:
    fun(obj)



    #error hasattr to solve and how can use it