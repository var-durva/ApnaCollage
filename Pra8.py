#Create Account class with 2 attributes -balance & account no.
#Create methods for debit, credit & printing the balance.

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc
    def debit(self, amount):
        self.balance=- amount
        print("Rs.", amount, "was debited")
        print("Total balance = ", self.get_balance())
    def credit(self, amount):
        self.balance =+ amount
        print("Rs.", amount, "was credited")
        print("Total balance = ", self.get_balance())
    def get_balance(self):
        return self.balance


bal1= Account(10000, 2342)
bal1.debit(20)
bal1.credit(30)
