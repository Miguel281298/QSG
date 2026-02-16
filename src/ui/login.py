import sys
from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, 
                             QPushButton, QMessageBox, QCheckBox)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt
from .pages.dashboard import Dashboard

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initialize_ui()
    
    def initialize_ui(self):
        self.setFixedSize(400, 250)
        self.setWindowTitle("Quetzal Sport Gym")
        self.generate_form()
        self.show()
    
    def generate_form(self):
        self.label = QLabel(self)
        logo = QPixmap("resource/logo.png")
        self.label.setPixmap(logo.scaled(150, 80, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))
        self.label.move(140, 10)
        
        user_label = QLabel("Usuario:", self)
        user_label.setFont(QFont('Arial', 20))
        user_label.move(20, 100)
        
        self.user_input = QLineEdit(self)
        self.user_input.resize(250, 30)
        self.user_input.setFont(QFont('Arial', 20))
        self.user_input.move(120, 98)
        
        password_label = QLabel("Password:", self)
        password_label.setFont(QFont('Arial', 20))
        password_label.move(20, 135)
        
        self.password_input = QLineEdit(self)
        self.password_input.resize(250, 30)
        self.password_input.setFont(QFont('Arial', 20))
        self.password_input.move(120, 133)
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.check_password = QCheckBox("Ver Contraseña", self)
        self.check_password.move(120, 165)
        
        self.check_password.toggled.connect(self.show_password)
        
        login_button = QPushButton("Login", self)
        login_button.setProperty("class", "btn-login")
        login_button.resize(120, 40)
        login_button.move(150, 200)
        
        login_button.clicked.connect(self.check_data)
    
    def show_password(self, clicked):
        if clicked:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            
    def check_data(self):
        user = self.user_input.text()
        password = self.password_input.text()
        
        if user == "" and password == "":
            QMessageBox.information(self, "Acceso correcto", "Bienvenido a QSG")
            self.main_window()
        else:
            QMessageBox.warning(self, "Acceso denegado", "Usuario o contraseña incorrectos")

    def main_window(self):
        self.dashboard = Dashboard()
        self.dashboard.showMaximized()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = LoginWindow()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion
    