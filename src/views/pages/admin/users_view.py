from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout)
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtCore import QRegularExpression

from utils.builders import *

class Users(QWidget):
    def __init__(self):
        super().__init__()  
        self.user_config = {
            "username": {"label": "Usuario", "widget": QLineEdit, "placeholder": "Ingrese el usuario",
                         "validator": QRegularExpressionValidator(QRegularExpression(r"^[a-zA-Z0-9_\-\.]+$"))},
            "password": {"label": "Password", "widget": QLineEdit, "placeholder": "Mín. 6 caracteres",
                         "validator": QRegularExpressionValidator(QRegularExpression(r"^[a-zA-Z0-9_\-\.]+$"))},
            "confirm": {"label": "Confirmación", "widget": QLineEdit, "placeholder": "Confirmar contraseña"},
            "btn_register": {"text": "Registrar", "widget": QPushButton},
            "btn_cancel": {"text": "Cancelar", "widget": QPushButton}
        }
        self.user_fields = {}

        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        main_layout.setSpacing(50)
        
        logo = create_image(350, 130, "logo.png")
        main_layout.addWidget(logo)
        
        self.title = create_label("Registro de Usuario", "title-label")
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section(self.title,
                                               "user-frame",
                                               self.user_config,
                                               self.user_fields))
        main_layout.addLayout(panels_layout)
        
        self.user_fields["password"].setEchoMode(QLineEdit.EchoMode.Password)
        self.user_fields["confirm"].setEchoMode(QLineEdit.EchoMode.Password)

        table_section = QVBoxLayout()
        table_section.setSpacing(10)

        table_title = create_label("Usuarios", "title-label")
        table_section.addWidget(table_title)
        
        self.users_table = create_table(["Usuario", "Puesto", "Editar", "Eliminar"], 
                                        resize_mode=QHeaderView.ResizeMode.ResizeToContents)
        header = self.users_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        table_section.addWidget(self.users_table)

        main_layout.addLayout(table_section)
        
        main_layout.addStretch()

        self.setLayout(main_layout)
        
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
            
    def clean_user_fields(self):
        for field in self.user_fields.values():
            if isinstance(field, QLineEdit):
                field.setText("")
                
    def edition_mode(self):
        self.title.setText("Edición de Usuario")
        self.user_fields["btn_register"].setText("Editar")
        for field in self.user_fields.values():
            if not isinstance(field, QPushButton):
                field.setProperty("class", "editing")
                field.style().unpolish(field)
                field.style().polish(field)
    
    def registration_mode(self):
        self.title.setText("Registro de Usuario")
        self.user_fields["btn_register"].setText("Registrar")
        for field in self.user_fields.values():
            if not isinstance(field, QPushButton):
                field.setProperty("class", "register")
                field.style().unpolish(field)
                field.style().polish(field)
                
    def confirm_action(self):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirmar Movimiento")
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setText("¿Estas seguro?")
        
        btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        btn_acept = msg_box.addButton("Si", QMessageBox.ButtonRole.ActionRole)
        
        msg_box.exec()
        
        if msg_box.clickedButton() == btn_acept:
            return True
        return False
    
    def update_row_data(self, row_index, data):
        values = [data.username, data.role.capitalize()]
        
        for col, val in enumerate(values):
            item = self.users_table.item(row_index, col)
            if item:
                item.setText(str(val))
