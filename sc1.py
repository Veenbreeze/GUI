class Bank:
    def __init__(self, account_name, amount):
        self.account_name = account_name
        self.amount = amount
        
    def deposit(self, deposited_amount):
        self.deposited_amount = deposited_amount
        if deposited_amount > 0:
            self.amount += deposited_amount
            print(f"{deposited_amount} TSH is added succesfull to {self.account_name} and your new balance is {self.amount}")
        else:
            print("No ammount deposited")


    def withdraw(self, withdraw_amount):
     if withdraw_amount > 0 <=self.amount:
        self.amount -= withdraw_amount
        print(f"{withdraw_amount} TSH is reduced to {self.account_name} and your new balance is {self.amount}")
     else:
        print("no amount withdrawed") 
    def checkbalance(self,):
       print(f"{self.amount} TSH is remained in {self.account_name}") 


a=Bank("CRDB",50000)  
a.deposit(1000)  
a.withdraw(10000) 
a.checkbalance()    