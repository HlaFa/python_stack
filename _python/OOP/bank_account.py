class BankAccount:
    def __init__(self, int_rate=.01, balance=0):
        self.int_rate=int_rate
        self.balance=balance
    def deposit(self, amount):
        self.balance +=amount
        return self 
    def withdraw(self, amount):
        if amount>self.balance :
            print ("Insufficient funds: Charging a $5 fee")
            self.balance -=5
        else:
            self.balance -=amount   
        return self    
    def display_account_info(self):
        print(f"Balance: ${self.balance}") 
        return self 
    def yield_interest(self):
        if  self.balance >0:
            self.balance +=self.balance*self.int_rate
        return self    

account_one=BankAccount(.02)     
account_two=BankAccount(.03)   

account_one.deposit(100).deposit(200).deposit(500).withdraw(300).yield_interest().display_account_info()
account_two.deposit(2000).deposit(500).withdraw(400).withdraw(100).withdraw(200).withdraw(300).yield_interest().display_account_info()
    
