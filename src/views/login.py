import sys
from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QGridLayout, QLabel, QWidget, 
                             QLineEdit, QPushButton, QMessageBox, QCheckBox)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from .pages.dashboard import Dashboard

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

        self.label = QLabel(self)
        logo = QPixmap("resource/logo.png")
        self.label.setPixmap(logo.scaled(150, 80, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        user_label = QLabel("Usuario:", self)
        user_label.setProperty("class", "form-label")

        self.user_input = QLineEdit(self)
        self.user_input.setProperty("class", "form-input")
        self.user_input.setPlaceholderText("Ingrese usuario")

        password_label = QLabel("Password:", self)
        password_label.setProperty("class", "form-label")

        self.password_input = QLineEdit(self)
        self.password_input.setProperty("class", "form-input")
        self.password_input.setPlaceholderText("Ingrese contraseña")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.check_data)

        self.check_password = QCheckBox("Ver Contraseña", self)
        self.check_password.setProperty("class", "checkbox-label")
        self.check_password.toggled.connect(self.show_password)

        login_button = QPushButton("Login", self)
        login_button.setProperty("class", "btn-login")
        login_button.clicked.connect(self.check_data)

        grid = QGridLayout()

        grid.addWidget(user_label, 0, 0)
        grid.addWidget(self.user_input, 0, 1, 1, 2)
        grid.addWidget(password_label, 1, 0)
        grid.addWidget(self.password_input, 1, 1, 1, 2)
        grid.addWidget(self.check_password, 2, 1)
        grid.addWidget(login_button, 3, 1)

        main_layout.addWidget(self.label)
        main_layout.addLayout(grid)
        self.setLayout(main_layout)

        main_layout.addStretch()

    def show_password(self, clicked):
        if clicked:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

    def check_data(self):
        user = self.user_input.text()
        password = self.password_input.text()
        
        if user == "admin" and password == "admin":
            QMessageBox.information(self, "Acceso correcto", "Bienvenido, Administrador")
            self.main_window(user)
        elif user == "" and password == "":
            QMessageBox.information(self, "Acceso correcto", "Bienvenido a QSG")
            self.main_window(user)
        else:
            QMessageBox.warning(self, "Acceso denegado", "Usuario o contraseña incorrectos")
            self.user_input.clear()
            self.password_input.clear()

    def main_window(self, user=None):
        self.dashboard = Dashboard(user, login_window=self)
        self.dashboard.showMaximized()
        self.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = LoginWindow()
    sys.exit(app.exec())