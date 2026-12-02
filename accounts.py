class Account():
    '''
    Creates a bank account object with a name and balance. The balance is set to 0 by default.
    :return: None
    '''

    def __init__(self, name, balance=0):
        self.__name = name
        self.__balance = balance
        self.set_balance(balance)

    def deposit(self, amount):
        if amount <= 0:
            return False
        else:
            self.set_balance(self.get_balance() + amount)
            return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.get_balance():
            return False
        else:
            self.set_balance(self.get_balance() - amount)
            return True

    def get_balance(self):
        return self.__balance

    def get_name(self):
        return self.__name

    def set_balance(self, amount):
        if amount < 0:
            self.__balance = 0
        else:
            self.__balance = amount

    def set_name(self, name):
        self.__name = name

    def __str__(self):
        return f'Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}'

class SavingAccount(Account):
    minimum = 100
    rate = 0.02
    def __init__(self, name):
        super().__init__(name, self.minimum)
        self.__deposit_count = 0

    def apply_interest(self):
        self.set_balance(self.get_balance() + (self.get_balance() * self.rate))

    def deposit(self, amount):
        success = super().deposit(amount)
        if success:
            self.__deposit_count += 1

        if self.__deposit_count == 5:
            self.apply_interest()
            self.__deposit_count = 0

        return success

    def withdraw(self, amount):
        if amount <= 0 or (super().get_balance() - amount) < self.minimum:
            return False
        else:
            super().set_balance(super().get_balance() - amount)
            return True

    def get_balance(self):
        return super().get_balance()

    def get_name(self):
        return super().get_name()

    def set_balance(self, amount):
        if amount < self.minimum:
            super().set_balance(self.minimum)
        else:
            super().set_balance(amount)

    def set_name(self, name):
        super().set_name(name)

    def __str__(self):
        return f'SAVING ACCOUNT: {super().__str__()}'
