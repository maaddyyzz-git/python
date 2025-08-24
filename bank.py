class BankAccount:
    __available_balance: int = 2500
    __pin = 112400

    @classmethod
    def show_balance(cls):
        print("Your balance is :" +str(cls.__available_balance))

    @classmethod
    def perform_deposit(cls):
        amount = int(input("Enter the amount to deposit "))
        cls.__available_balance = cls.__available_balance + amount
        user_input = input("Do you want to display the balance : (Y/N)")
        if user_input == "Y" :
            cls.show_balance()
        print("Amount is successfully credited")
    @classmethod
    def operate_withdraw(cls):
        amount = int(input("Enter the amount you want to withdraw"))
        cls.available_balance = cls.__available_balance - amount
        user_input = input("Do you want to display the balance : (Y/N)")
        if user_input == "Y" :
            cls.show_balance()
        print("Transaction completed")

    @classmethod
    def check_pin(cls,pin_from_user):
        if pin_from_user == cls.__pin:
            return True
        else:
            return  False

user_pin = int(input("Enter the Pin"))
acc=BankAccount()

if acc.check_pin(user_pin):
    while True :
        print("\n===== BANK MENU =====")
        print("1. Check Balance")
        print("2. Cash Withdrawal")
        print("3. Cash Deposit")
        print("4. Exit")
        operation = int(input("Enter your choice: "))
        match operation:
            case 1:
                acc.show_balance()
            case 2:
                acc.operate_withdraw()
            case 3:
                acc.perform_deposit()
            case 4:
                print("Thank you for banking with us")
                break
            case _ :
                print("Invalid choice")
else:
    print("Invalid pin")