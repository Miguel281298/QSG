import sys
from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QGridLayout, QWidget, 
                             QLineEdit, QMessageBox, QCheckBox)

from .pages.dashboard import Dashboard
from controllers.auth_controller import authenticate
from utils.components import image, create_label, create_button, create_line_edit

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initialize_ui()

    def initialize_ui(self):
        self.setFixedSize(400, 260)
        self.setWindowTitle("Quetzal Sport Gym")
        self.generate_form()
        self.show()

    def generate_form(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 0, 30, 0)
        main_layout.setSpacing(10)

        main_layout.addStretch()

        logo = image(150, 80, "resource/logo.png")

        user_label = create_label("Usuario:", "form-label")
        self.user_input = create_line_edit("Ingrese usuario", "form-input")

        password_label = create_label("Password:", "form-label")
        self.password_input = create_line_edit("Ingrese contraseña", "form-input")
        
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.check_data)

        self.check_password = QCheckBox("Ver Contraseña", self)
        self.check_password.setProperty("class", "checkbox-label")
        self.check_password.toggled.connect(self.show_password)

        login_button = create_button("Login", "btn-login")
        login_button.clicked.connect(self.check_data)

        grid = QGridLayout()

        grid.addWidget(user_label, 0, 0)
        grid.addWidget(self.user_input, 0, 1, 1, 2)
        grid.addWidget(password_label, 1, 0)
        grid.addWidget(self.password_input, 1, 1, 1, 2)
        grid.addWidget(self.check_password, 2, 1)
        grid.addWidget(login_button, 3, 1)

        main_layout.addWidget(logo)
        main_layout.addLayout(grid)
        self.setLayout(main_layout)

        main_layout.addStretch()

    def show_password(self, clicked):
        if clicked:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

    def check_data(self):
        username = self.user_input.text()
        password = self.password_input.text()
        
        result = authenticate(username, password)

        if result["success"]:
            QMessageBox.information(self, "Éxito", "Bienvenido a QSG")
            self.main_window(result["role"])
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def main_window(self, user=None):
        self.dashboard = Dashboard(user, login_window=self)
        self.dashboard.showMaximized()
        self.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = LoginWindow()
    sys.exit(app.exec())