import sys
from PyQt6.QtWidgets import QApplication
from ui.login import LoginWindow

def main():
    app = QApplication(sys.argv)
    with open("src/styles.qss", "r") as file:
            app.setStyleSheet(file.read())

    login = LoginWindow()
    login.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()