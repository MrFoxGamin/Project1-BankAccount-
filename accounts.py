class Account():
    '''
    Creates a bank account object with a name and balance. The balance is set to 0 by default.
    :return: None
    '''

    def __init__(self, name: str, balance: float=0.0) -> None:
        '''
        Initializes the account with a name and balance.
        :param name: The name of the account holder.
        :param balance: The initial balance of the account.
        
        return: None
        '''
        self.__name = name
        self.__balance = balance
        self.set_balance(balance)

    def deposit(self, amount: float) -> bool:
        '''
        Deposits a specified amount into the account.
        :param amount: The amount to deposit.
        :return: True if the deposit was successful, False otherwise.
        '''
        if amount <= 0:
            return False
        else:
            self.set_balance(self.get_balance() + amount)
            return True

    def withdraw(self, amount: float) -> bool:
        '''
        Withdraws a specified amount from the account.
        :param amount: The amount to withdraw.
        :return: True if the withdrawal was successful, False otherwise.
        '''
        if amount <= 0 or amount > self.get_balance():
            return False
        else:
            self.set_balance(self.get_balance() - amount)
            return True

    def get_balance(self) -> float:
        '''
        Returns the current balance of the account.
        :return: The current balance.
        '''
        return self.__balance

    def get_name(self) -> str:
        '''
        Returns the name of the account holder.
        :return: The name of the account holder.
        '''
        return self.__name

    def set_balance(self, amount: float) -> None:
        '''
        Sets the balance of the account.
        :param amount: The new balance.
        :return: None
        '''
        if amount < 0:
            self.__balance = 0
        else:
            self.__balance = amount

    def set_name(self, name: str) -> None:
        '''
        Sets the name of the account holder.
        :param name: The new name of the account holder.
        :return: None
        '''
        self.__name = name

    def __str__(self) -> str:
        '''
        Returns a string representation of the account.
        :return: A string representing the account.
        '''
        return f'Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}'

class SavingAccount(Account):
    minimum = 100
    rate = 0.02
    def __init__(self, name: str, balance: float=minimum, depositCount: int=0) -> None:
        '''
        Initializes the saving account with a name, balance, and deposit count.
        :param name: The name of the account holder.
        :param balance: The initial balance of the account.
        :param depositCount: The number of deposits made to the account.
        :return: None
        '''
        super().__init__(name, balance)
        self.__deposit_count = depositCount

    def apply_interest(self) -> None:
        '''
        Applies interest to the account balance based on the current balance and interest rate.
        :return: None
        '''
        self.set_balance(self.get_balance() + (self.get_balance() * self.rate))

    def deposit(self, amount: float) -> bool:
        '''
        Deposits a specified amount into the saving account and increments the deposit count.
        If the deposit count reaches 5, interest is applied to the account balance.
        :param amount: The amount to deposit.
        :return: True if the deposit was successful, False otherwise.
        '''
        success = super().deposit(amount)
        if success:
            self.__deposit_count += 1

        if self.__deposit_count == 5:
            self.apply_interest()
            self.__deposit_count = 0

        return success

    def withdraw(self, amount: float) -> bool:
        '''
        Withdraws a specified amount from the saving account, ensuring that the balance does not fall below the minimum required balance.
        :param amount: The amount to withdraw.
        :return: True if the withdrawal was successful, False otherwise.
        '''
        if amount <= 0 or (super().get_balance() - amount) < self.minimum:
            return False
        else:
            super().set_balance(super().get_balance() - amount)
            return True

    def get_balance(self) -> float:
        '''
        Returns the current balance of the saving account.
        :return: The current balance.
        '''
        return super().get_balance()

    def get_name(self) -> str:
        '''
        Returns the name of the account holder.
        :return: The name of the account holder.
        '''
        return super().get_name()

    def set_balance(self, amount: float):
        '''
        Sets the balance of the saving account, ensuring that it does not fall below the minimum required balance.
        :param amount: The new balance.
        :return: None
        '''
        if amount < self.minimum:
            super().set_balance(self.minimum)
        else:
            super().set_balance(amount)

    def set_name(self, name: str):
        '''
        Sets the name of the account holder.
        :param name: The new name of the account holder.
        :return: None
        '''
        super().set_name(name)

    def get_deposit_count(self) -> int:
        '''
        Returns the number of deposits made to the saving account.
        :return: The number of deposits.
        '''
        return self.__deposit_count

    def __str__(self) -> str:
        '''
        Returns a string representation of the saving account.
        :return: A string representing the saving account.'''
        return f'SAVING ACCOUNT: {super().__str__()}'
