class College:
    collegename = "Modern College"   # static (class) variable - 1 memory

    def __init__(self):
        self.studentname = "prashant"  # instance variable - separate memory for each object


# object creation
principal = College()
teacher = College()
accountant = College()

print("principal =", principal.collegename, "....", principal.studentname)
print("teacher   =", teacher.collegename,   "....", teacher.studentname)
print("accountant=", accountant.collegename,"....", accountant.studentname)

# modifying class variable (static variable)
College.collegename = "HBD"

# modifying instance variable (only for principal)
principal.studentname = "prashant jha"

print("principal =", principal.collegename, "|", principal.studentname)
print("teacher   =", teacher.collegename,   "|", teacher.studentname)
print("accountant=", accountant.collegename,"|", accountant.studentname)
