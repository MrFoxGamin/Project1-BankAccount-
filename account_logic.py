from gui2 import Ui_LoggedInWindow
from PyQt6.QtWidgets import QMainWindow
import csv

class AccountLogic(QMainWindow, Ui_LoggedInWindow):
    def __init__(self, user):
        super().__init__()
        self.setupUi(self)
        self.user = user
        self.HelloLabel.setText(f"Hello, {self.user[0]} {self.user[1]}!")
        self.BalanceLabel.setText(f"Balance: ${self.user[3]}")
        self.ProcessButton.clicked.connect(self.process_transaction)
        self.LogoutButton.clicked.connect(self.logout)

    def process_transaction(self):
        pass
        
    def logout(self):
        self.close()

    