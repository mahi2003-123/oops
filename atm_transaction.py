class BankDetails:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"{amount} credited to your account. the new balance is{self.balance}")
    def withdraw(self,amount):
        if self.balance<amount:
            print("insufficent balance")
        else:
            self.balance=self.balance-amount
            print(f"{amount} deducted from the account new balance is {self.balance}")
    def get_balance(self):
        return self.balance
amount=BankDetails('arjun',10000)
print(amount.deposit(1000))
print(amount.withdraw(500))
print(amount.get_balance())
