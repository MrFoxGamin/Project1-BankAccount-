from gui2 import Ui_LoggedInWindow
from PyQt6.QtWidgets import QMainWindow
import csv

class AccountLogic(QMainWindow, Ui_LoggedInWindow):
    def __init__(self, user):
        super().__init__()
        self.setupUi(self)
        self.user = user
        self.HelloLabel.setText(f"Hello, {self.user['first_name']} {self.user['last_name']}!")
        self.BalanceLabel.setText(f"Balance: ${self.user['balance']}")
        self.ProcessButton.clicked.connect(self.process_transaction)
        self.LogoutButton.clicked.connect(self.logout)

    