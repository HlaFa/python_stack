from bank_account import BankAccount
class User:
    def __init__(self,name):
        self.name=name
        self.accounts={}

    def add_account(self,account_name,int_rate=.02,balance=0) :
        self.accounts[account_name]  =BankAccount(int_rate,balance)
        return self  

    def make_deposit(self,amount,account_name):
        if account_name in self.accounts:
            self.accounts[account_name].deposit(amount)  
        else:
           print("No account Name Found")     
        return self

    def make_withdrawal(self,amount,account_name):
        if account_name in self.accounts:
            self.accounts[account_name].withdraw(amount)  
        else:
           print("No account Name Found")     
        return self
    
    def display_user_balance(self,account_name):
        if account_name in self.accounts:
            print (f"{account_name} for {self.name} exsists")
            self.accounts[account_name].display_account_info()
        else:
           print("No account Name Found")     
        return self
    
    def yield_interest(self,account_name):
        if account_name in self.accounts:
           print (f"{account_name} for {self.name} exsists")
           self.accounts[account_name].yield_interest()
        else:
           print("No account Name Found")     
        return self

first_user=User("Hala")  
first_user.add_account("Saving",.03,2000)
first_user.add_account("Checking",.07)

first_user.make_deposit(500,"Checking").make_withdrawal(200,"Saving")
first_user.display_user_balance("Checking")

first_user.yield_interest("Saving").display_user_balance("Saving")
first_user.display_user_balance("saving")






