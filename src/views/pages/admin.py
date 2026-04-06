from PyQt6.QtWidgets import (QMainWindow, QWidget, QLabel, QHBoxLayout, 
                             QVBoxLayout, QStackedWidget, QToolButton, 
                             QButtonGroup, QGraphicsDropShadowEffect)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

class Admin(QWidget):
    def __init__(self):
        super().__init__()  
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Pantalla de Administración"))
        self.setLayout(layout)