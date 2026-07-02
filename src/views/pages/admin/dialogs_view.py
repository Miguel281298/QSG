from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QMessageBox
from utils.components import create_label, create_line_edit, create_button

class DialogConfirmation(QDialog):
    def __init__(self, parent=None, user=""):
        super().__init__(parent)
        self.setWindowTitle("Confirmar acción")
        self.setModal(True)
        self.setFixedSize(255, 155)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 0, 10, 10)
        
        label = create_label(f"Contraseña {user}", "form-label confirm-label")
        
        self.password = create_line_edit("Ingrese la contraseña", "form-input")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.btn_confirm = create_button("Confirmar", "btn-confirm")
        
        layout = QHBoxLayout()
        layout.addWidget(self.btn_confirm)
        
        main_layout.addWidget(label)
        main_layout.addWidget(self.password)
        main_layout.addLayout(layout)
        
        self.setLayout(main_layout)
        
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
        self.password.clear()