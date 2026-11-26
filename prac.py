class Bank_Account:
    def __init__(self, account_name, amount, acc_num):
        self.account_name = account_name
        self.amount = amount
        self.acc_num = acc_num

    def __str__(self):
        return(self.account_name)

c1 = Bank_Account("Auwais", 1000.0, 1223334)
print(c1.account_name, c1.amount, c1.acc_num)
print(c1)