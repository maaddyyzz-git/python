class BankAccount:
    def __init__(self,acc_no,balance):
        self.__account_no = acc_no
        self.__balance = balance
    def deposit(self):
        amount = int(input("Enter the amount :\t"))
        if amount <= 0 :
            return -1
        else :
            self.__balance = self.__balance + amount
    def withdraw(self):
        amount = int(input("Enter the amount :\t"))
        if amount <= 0 :
            return -1
        else:
            self.__balance = self.__balance - amount
    def get_balance(self):
        return self.__balance
    def get_acc_no(self):
        return self.__account_no
acc = BankAccount(445695741556874,25000)

acc.deposit()
print(acc.get_balance())