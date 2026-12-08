from gui1 import Ui_MainWindow
from account_logic import AccountLogic
from PyQt6.QtWidgets import QApplication, QMainWindow
import csv
from accounts import Account, SavingAccount

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        '''
        Initializes the login window and sets up the UI.
        :return: None
        '''
        super().__init__()
        self.setupUi(self)
        self.LoginButton.clicked.connect(self.login)
        self.SignUpButton.clicked.connect(self.sign_up)
        self.logged_in_user = None
        self.account_object = None

    def login(self) -> None:
        '''
        Handles the login logic by checking the file for the user's credentials and checking which account type is selected, then creates an account onject and hands it to open_logged_in_window() to open the next window.
        :return: None
        '''
        if self.FNameInput.text().strip() == "" or self.LNameInput.text().strip() == "" or self.PinInput.text().strip() == "":
            self.TextBox.setText("Please fill in all fields.")
            return

        if len(self.PinInput.text().strip()) != 4 or not self.PinInput.text().strip().isdigit():
            self.TextBox.setText("PIN must be a 4-digit number.")
            return

        if self.CheckingsRadio.isChecked():
            with open('accounts.csv', mode='r') as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip header row if present
                for row in reader:
                    if row[0].strip() == self.FNameInput.text().strip().lower() and row[1].strip() == self.LNameInput.text().strip().lower() and row[2].strip() == self.PinInput.text().strip() and row[4].strip() == 'checkings':
                        self.logged_in_user = row
                        self.account_object = Account(row[0], float(row[3]))
                        self.open_logged_in_window()
                        return
        elif self.SavingsRadio.isChecked():
            account_found = False
            savings_found = False
            with open('accounts.csv', mode='r') as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip header row if present
                for row in reader:
                    if row[0].strip() == self.FNameInput.text().strip().lower() and row[1].strip() == self.LNameInput.text().strip().lower() and row[2].strip() == self.PinInput.text().strip():
                        account_found = True
                        if row[4].strip() == 'savings':
                            savings_found = True
            if account_found and savings_found:
                with open('accounts.csv', mode='r') as file:
                    reader = csv.reader(file)
                    next(reader, None)  # Skip header row if present
                    for row in reader:
                        if row[0].strip() == self.FNameInput.text().strip().lower() and row[1].strip() == self.LNameInput.text().strip().lower() and row[2].strip() == self.PinInput.text().strip() and row[4].strip() == 'savings':
                            self.logged_in_user = row
                            self.account_object = SavingAccount(row[0], float(row[3]), int(row[5]))
                            self.open_logged_in_window()
                            return        

            elif account_found:
                self.TextBox.setText("User does not have savings account.")
                return

        else:
            self.TextBox.setText("Please select an account type.")
            return

        self.TextBox.setText("Invalid credentials. Please try again.")

    def sign_up(self) -> None:
        '''
        Handles the sign-up logic by checking if the user already has an account and 
        creating a new account if they don't. If the user doesn't have a checkings account, 
        they create both when selecting savings. If the user already has a checkings account, 
        they can create a savings account. If the user already has both accounts, they cannot 
        create another.
        :return: None
        '''
        first_name = self.FNameInput.text().strip().lower()
        last_name = self.LNameInput.text().strip().lower()
        pin = self.PinInput.text().strip()

        if first_name == "" or last_name == "" or pin == "":
            self.TextBox.setText("Please fill in all fields.")
            return

        if len(pin) != 4 or not pin.isdigit():
            self.TextBox.setText("PIN must be a 4-digit number.")
            return

        checkings_found = False
        savings_found = False

        with open('accounts.csv', mode='r') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header row if present
            for row in reader:
                if row[0].strip() == first_name and row[1].strip() == last_name and row[2].strip() == pin:
                    if row[4].strip() == "checkings":
                        checkings_found = True
                    if row[4].strip() == "savings":
                        savings_found = True
        if self.CheckingsRadio.isChecked():
            account_type = "checkings"
        elif self.SavingsRadio.isChecked():
            account_type = "savings"
        else:
            self.TextBox.setText("Please select an account type.")
            return

        with open('accounts.csv', mode='a', newline='') as file:
            writer = csv.writer(file)
            if account_type == 'checkings' and not checkings_found:
                writer.writerow([first_name, last_name, pin, 0.0, account_type])
                self.TextBox.setText(f"Checkings account created for {first_name.capitalize()} {last_name.capitalize()}.")
            elif account_type == "checkings" and checkings_found:
                self.TextBox.setText(f"Checkings account already exists for {first_name.capitalize()} {last_name.capitalize()}.")
            elif account_type == 'savings' and not savings_found and checkings_found:
                writer.writerow([first_name, last_name, pin, 100.0, account_type, 0])
                self.TextBox.setText(f"Savings account created for {first_name.capitalize()} {last_name.capitalize()}.")
            elif account_type == 'savings' and not checkings_found and savings_found:
                self.TextBox.setText("Error in CSV file. Missing checkings account.")
            elif account_type == "savings" and savings_found:
                self.TextBox.setText(f"Savings account already exists for {first_name.capitalize()} {last_name.capitalize()}.")
            else:
                writer.writerow([first_name, last_name, pin, 0.0, "checkings"])
                writer.writerow([first_name, last_name, pin, 100.0, account_type, 0])
                self.TextBox.setText(f"Checkings & savings created for {first_name.capitalize()} {last_name.capitalize()}.")

    def open_logged_in_window(self) -> None:
        '''
        Opens the account window for the logged in user and closes the login window.'''
        self.account_logic_window = AccountLogic(self.logged_in_user, self.account_object)
        self.account_logic_window.show()
        self.close()