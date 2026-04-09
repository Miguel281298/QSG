from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QGridLayout, QWidget, 
                             QLineEdit, QMessageBox, QCheckBox)

from utils.components import create_image, create_label, create_button, create_line_edit

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initialize_ui()

    def initialize_ui(self):
        self.setFixedSize(400, 260)
        self.setWindowTitle("Quetzal Sport Gym")
        self.generate_form()

    def generate_form(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 0, 30, 0)
        main_layout.setSpacing(10)

        main_layout.addStretch()

        logo = create_image(150, 80, "resource/logo.png")

        user_label = create_label("Usuario:", "form-label")
        self.user_input = create_line_edit("Ingrese usuario", "form-input")

        password_label = create_label("Password:", "form-label")
        self.password_input = create_line_edit("Ingrese contraseña", "form-input")
        
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.check_password = QCheckBox("Ver Contraseña", self)
        self.check_password.setProperty("class", "checkbox-label")
        self.check_password.toggled.connect(self.toggle_password)

        self.login_button = create_button("Login", "btn-login")

        grid = QGridLayout()

        grid.addWidget(user_label, 0, 0)
        grid.addWidget(self.user_input, 0, 1, 1, 2)
        grid.addWidget(password_label, 1, 0)
        grid.addWidget(self.password_input, 1, 1, 1, 2)
        grid.addWidget(self.check_password, 2, 1)
        grid.addWidget(self.login_button, 3, 1)

        main_layout.addWidget(logo)
        main_layout.addLayout(grid)
        self.setLayout(main_layout)

        main_layout.addStretch()

    def toggle_password(self, is_checked):
        mode = QLineEdit.EchoMode.Normal if is_checked else QLineEdit.EchoMode.Password
        self.password_input.setEchoMode(mode)
        
    def show_notification(self, titulo, mensaje, tipo="info"):
        msg = QMessageBox(self)
        msg.setWindowTitle(titulo)
        msg.setText(mensaje)
        
        iconos = {
            "info": QMessageBox.Icon.Information,
            "warning": QMessageBox.Icon.Warning
        }
        
        msg.setIcon(iconos.get(tipo, QMessageBox.Icon.Information))
        msg.exec()