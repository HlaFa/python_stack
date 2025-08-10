class User:
    def __init__(self,name,account_balance=0):
        self.name=name
        self.account_balance=account_balance

    def make_deposit(self,amount):
        self.account_balance+=amount

    def make_withdrawal(self,amount):
        if amount > self.account_balance:
            print("You cant withdrawal please check your account balance")
        else:
            self.account_balance-=amount 

    def display_user_balance(self):
        print(f"User: {self.name}, Balance: ${self.account_balance}")

    def transfer_money(self, other_user, amount):
        if amount > self.account_balance:
            print("You cant transfer please check your account balance")
        else:
            self.account_balance -=amount
            other_user.account_balance +=amount
            print(f"{self.name} transfer ${amount} to {other_user.name} ")

first_user=User("Hala")  
second_user=User("Marah")    
third_user=User("Mais",500)   
first_user.make_deposit(200)
first_user.make_deposit(100)
first_user.make_deposit(50)
first_user.make_withdrawal(200)
first_user.display_user_balance()

second_user.make_deposit(500)
second_user.make_deposit(300)
second_user.make_withdrawal(100)
second_user.make_withdrawal(200)
second_user.display_user_balance()

third_user.make_deposit(1000)
third_user.make_withdrawal(100)
third_user.make_withdrawal(300)
third_user.make_withdrawal(200)
third_user.display_user_balance()

second_user.transfer_money(third_user,200)
third_user.transfer_money(first_user,50)

third_user.display_user_balance()
first_user.display_user_balance()

first_user.make_withdrawal(500)
first_user.transfer_money(third_user,250)





