from bank_account import BankAccount
class User:
    def __init__(self,name,int_rate=0.02, balance=0):
        self.name=name
        self.account=BankAccount(int_rate,balance)

    def make_deposit(self,amount):
        self.account.deposit(amount)
        return self
    
    def make_withdrawal(self,amount):
        self.account.withdraw(amount)
        return self
    
    def display_user_balance(self):
        self.account.display_account_info()
        return self
    
    def yield_interest(self):
        self.account.yield_interest()
        return self
    
first_user =User("Hala",.04,3000)    
first_user.make_deposit(1000).make_withdrawal(1000)
first_user.display_user_balance()

first_user.yield_interest().display_user_balance()