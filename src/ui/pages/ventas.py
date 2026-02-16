from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, 
                             QPushButton, QMessageBox, QCheckBox)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt

class Ventas(QWidget):
    def __init__(self):
        super().__init__()
        self.initialize_ui()
    
    def initialize_ui(self):
        self.setWindowTitle("Ventas - Quetzal Sport Gym")    
        self.show()