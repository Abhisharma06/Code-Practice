# 14. Create a Class BankAccount
# Write a Python class named BankAccount with the following methods:
# deposit(amount)
# withdraw(amount)
# show_balance()
# Create an object of the class and demonstrate all three methods.

class BankAccount:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print("Current Balance:", self.balance)



account = BankAccount()

account.deposit(500)
account.deposit(300)
account.show_balance()

account.withdraw(200)
account.show_balance()

account.withdraw(700)  

    
    