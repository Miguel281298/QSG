from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, 
                             QPushButton, QMessageBox, QCheckBox, QVBoxLayout)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt

class Ventas(QWidget):
    def __init__(self):
        super().__init__()  
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Pantalla de Ventas"))
        self.setLayout(layout)