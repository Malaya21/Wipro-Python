class Rbi:
    def home_loan(self):
        print("Home loan rate of interest is 7.5.")
    def car_loan(self):
        print('Car loan is 8%')
class Sbi(Rbi):
     def home_loan(self):
        print("Home loan rate of interest is 8.5.")
        super().home_loan() #This help to access the parent class method

obj = Sbi()

obj.home_loan()
obj.car_loan()