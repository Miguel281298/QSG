from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, QPushButton,
                            QMessageBox, QCheckBox, QHBoxLayout, QVBoxLayout, 
                            QFormLayout, QTableWidget, QTableWidgetItem)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt

class Miembros(QWidget):
    def __init__(self):
        super().__init__()  
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Pantalla de Miembros"))
        self.setLayout(layout)