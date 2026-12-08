from login_logic import *

def main() -> None:
    '''
    Runs the main application loop for the banking application.
    :return: None
    '''
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == "__main__":
    main()