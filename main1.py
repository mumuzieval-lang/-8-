class Account:
    def __init__(self, account_number, pin, balance):
        self.__account_number = account_number
        self.__pin = pin
        self.__balance = balance

    def deposit(self, amount, pin):
        if pin == self.__pin:
            if amount > 0:
                self.__balance += amount
                print(f"Поролнение{amount}")
            else:
                print("сумма должна быть больше ноля")
        else:
    
            print("неверный ПИН")


    def withdraw(self, amount, pin):
        if pin == self.__pin:
            if 0 < amount <= self.__balance:
                self.__balance -= amount
                print(f"Снято{amount}")
            else:
                print("недостаточно средств или неверная сумма")
        else:
            print("неверный ПИН")

            

    def get_balance(self, pin):
        if pin == self.__pin:
            print(f"Баланс{self.__balance}")
            return self.__balance
        else:
            print("неверный ПИН")
            return None

acc = Account("123456", 4321, 1000)
acc.get_balance(4321)
acc.deposit(500, 4321)
acc.withdraw(300, 4321)
acc.get_balance(4321)
acc.withdraw(2000, 1111)