from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QMessageBox
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator

from utils.components import create_label, create_line_edit, create_button

class DialogInput(QDialog):
    def __init__(self, parent=None, label_text="", placeholder_text="", is_password=False):
        super().__init__(parent)
        self.setWindowTitle("Confirmar acción")
        self.setModal(True)
        self.setFixedSize(255, 155)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 0, 10, 10)
        
        label = create_label(label_text, "form-label")
        self.input = create_line_edit(placeholder_text, "form-input")
        self.btn_accept = create_button("Aceptar", "btn-accept")
        
        if is_password: 
            self.input.setEchoMode(QLineEdit.EchoMode.Password)
        else:
            regex = QRegularExpression(r'^[a-zA-Z0-9._()\[\]-]+$')
            validator = QRegularExpressionValidator(regex, self.input)
            self.input.setValidator(validator)
        
        layout = QHBoxLayout()
        layout.addWidget(self.btn_accept)
        
        main_layout.addWidget(label)
        main_layout.addWidget(self.input)
        main_layout.addLayout(layout)
        
        self.setLayout(main_layout)
        
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
        self.input.clear()