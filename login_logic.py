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
        if self.FNameInput.text().strip() == "" or self.LNameInput.text().strip() == "" or self.PinInput.text().strip() == "":
            self.TextBox.setText("Please fill in all fields.")
            return

        if len(self.PinInput.text().strip()) != 4 or not self.PinInput.text().strip().isdigit():
            self.TextBox.setText("PIN must be a 4-digit number.")
            return

        if self.CheckingsRadio.isChecked():
            with open('accounts.csv', mode='r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0].strip() == self.FNameInput.text().strip().lower() and row[1].strip() == self.LNameInput.text().strip().lower() and row[2].strip() == self.PinInput.text().strip():
                        self.logged_in_user = row
                        self.open_logged_in_window()
                        return
        elif self.SavingsRadio.isChecked():
            UserFound = False
            with open('accounts.csv', mode='r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0].strip() == self.FNameInput.text().strip().lower() and row[1].strip() == self.LNameInput.text().strip().lower() and row[2].strip() == self.PinInput.text().strip() and row[4].strip() == 'savings':
                        self.logged_in_user = row
                        self.open_logged_in_window()
                        return
                    else:
                        UserFound = True
            if UserFound:
                self.TextBox.setText("User does not have savings account.")
                return

        else:
            self.TextBox.setText("Please select an account type.")
            return

        self.TextBox.setText("Invalid credentials. Please try again.")

    def sign_up(self):
        first_name = self.FNameInput.text().strip().lower()
        last_name = self.LNameInput.text().strip().lower()
        pin = self.PinInput.text().strip()

        if first_name == "" or last_name == "" or pin == "":
            self.TextBox.setText("Please fill in all fields.")
            return

        if len(pin) != 4 or not pin.isdigit():
            self.TextBox.setText("PIN must be a 4-digit number.")
            return

        with open('accounts.csv', mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0].strip() == first_name and row[1].strip() == last_name and row[2].strip() == pin and row[4].strip() == ('checkings' if self.CheckingsRadio.isChecked() else 'savings'):
                    self.TextBox.setText("Account already exists.")
                    return

        account_type = 'checkings' if self.CheckingsRadio.isChecked() else 'savings'

        with open('accounts.csv', mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([first_name, last_name, pin, 100, account_type])
            self.TextBox.setText(f"{account_type.capitalize()} account created successfully for {first_name} {last_name}.")

    def open_logged_in_window(self):
        self.account_logic_window = AccountLogic(self.logged_in_user)
        self.account_logic_window.show()
        self.close()