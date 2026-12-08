from gui2 import Ui_LoggedInWindow
from PyQt6.QtWidgets import QMainWindow
import csv
from accounts import Account, SavingAccount

class AccountLogic(QMainWindow, Ui_LoggedInWindow):
    def __init__(self, user: list[str], account_object: Account) -> None:
        '''
        Initializes the account logic window with the logged in user's information and account object.
        :param user: A list containing the user's first name, last name, PIN, balance, and type of account.
        :param account_object: The account object associated with the logged-in user.
        :return: None
        '''
        super().__init__()
        self.setupUi(self)
        self.user = user
        self.account_object = account_object
        self.HelloLabel.setText(f"Hello, {self.user[0].capitalize()} {self.user[1].capitalize()}!")
        self.BalanceLabel.setText(f"Balance: ${self.account_object.get_balance():.2f}")
        self.ProcessButton.clicked.connect(self.process_transaction)
        self.LogoutButton.clicked.connect(self.logout)

    def process_transaction(self) -> None:
        '''
        Processes a deposit or withdrawal transaction based on user input.
        :return: None
        '''
        if self.AmountInput.text().strip() == "":
            self.BalanceLabel.setText("Please enter an amount.")
            return

        if not self.AmountInput.text().strip().replace('.', '', 1).isdigit():
            self.BalanceLabel.setText("Please enter a valid amount.")
            return

        amount = float(self.AmountInput.text().strip())

        if self.DepositRadio.isChecked():
            success = self.account_object.deposit(amount)
            if success:
                self.BalanceLabel.setText(f"Deposit successful. New balance: ${self.account_object.get_balance():.2f}")
                self.update_balance_in_csv()
            else:
                self.BalanceLabel.setText("Deposit failed. Please enter a valid amount.")

        elif self.WithdrawRadio.isChecked():
            success = self.account_object.withdraw(amount)
            if success:
                self.BalanceLabel.setText(f"Withdrawal successful. New balance: ${self.account_object.get_balance():.2f}")
                self.update_balance_in_csv()
            else:
                self.BalanceLabel.setText("Withdrawal failed. Please enter a valid amount.")
        else:
            self.BalanceLabel.setText("Please select a transaction type.")

    def update_balance_in_csv(self) -> None:
        '''
        Updates the csv file to have the balance change to match the transaction that just happened.
        :return: None
        '''
        rows = []
        with open('accounts.csv', mode='r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows:
            if row[0].strip() == self.user[0].strip() and row[1].strip() == self.user[1].strip() and row[2].strip() == self.user[2].strip() and row[4].strip() == self.user[4].strip():
                row[3] = str(self.account_object.get_balance())
                if isinstance(self.account_object, SavingAccount):
                    row[5] = str(self.account_object.get_deposit_count())

        with open('accounts.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)


        
    def logout(self) -> None:
        '''
        Closes the window and reopens the login window.
        :return: None
        '''
        from login_logic import Logic
        self.logic_window = Logic()
        self.logic_window.show()
        self.close()

    