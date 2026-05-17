class BankAccount:
    def __init__(self, name, balance):
        self.__name= name
        self.__balance = balance

    def accountdetails(self):
        print(f" Hello Dear {self.__name}!")
        print(f"Your Balance is {self.__balance}")