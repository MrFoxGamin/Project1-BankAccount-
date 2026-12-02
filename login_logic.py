from gui1 import Ui_MainWindow
from account_logic import AccountLogic
from PyQt6.QtWidgets import QApplication, QMainWindow
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.LoginButton.clicked.connect(self.login)
        self.SignUpButton.clicked.connect(self.sign_up)
        self.logged_in_user = None

    def login(self):
        first_name = self.FNameInput.text()
        last_name = self.LNameInput.text()
        pin = self.lineEdit_3.text()

        with open('accounts.csv', mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == first_name and row[1] == last_name and row[2] == pin:
                    self.logged_in_user = row
                    self.open_logged_in_window()
                    return

        self.TextBox.setText("Invalid credentials. Please try again.")

    def sign_up(self):
        pass