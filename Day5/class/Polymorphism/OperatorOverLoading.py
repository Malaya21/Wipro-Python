# class Deposit:
#     def __init__(self,cash):
#         self.cash = cash

# d1 = Deposit(1000)
# d2 = Deposit(2000)
# print(d1+d2)



class Deposit:
    def __init__(self, cash):
        self.cash = cash

    def __add__(self, other):   # magic method
        return self.cash + other.cash


d1 = Deposit(1000)
d2 = Deposit(2000)

print("Total cash deposit amount =", d1 + d2)
