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
        first_name = self.FNameInput.text().strip().lower()
        last_name = self.LNameInput.text().strip().lower()
        pin = self.lineEdit_3.text().strip()

        with open('accounts.csv', mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0].strip() == first_name and row[1].strip() == last_name and row[2].strip() == pin:
                    print(f"Login successful for {first_name} {last_name}.")
                    self.logged_in_user = row
                    self.open_logged_in_window()
                    return

        self.TextBox.setText("Invalid credentials. Please try again.")

    def sign_up(self):
        pass

    def open_logged_in_window(self):
        self.account_logic_window = AccountLogic(self.logged_in_user)
        self.account_logic_window.show()
        self.close()