from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QButtonGroup)
from PyQt6.QtCore import Qt

from utils.components import create_nav_btn
from utils.effects import black_shadow

class Admin(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # ===== Central Widget =====
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        main_layout.setContentsMargins(0, 0, 10, 0)
        main_layout.setSpacing(20)

        # ===== Side Panel =====
        side_container = QWidget()
        side_container.setObjectName("sidePanel")
        side_container.setFixedWidth(100)
        
        side_layout = QVBoxLayout()
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(0)
        side_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        side_container.setLayout(side_layout)

        # ===== Navegation Group =====
        self.nav_group = QButtonGroup()
        self.nav_group.setExclusive(True)
        
        # Create navegation buttons
        self.btn_users = create_nav_btn("Usuarios", "resource/users.png", side_layout, self.nav_group)
        self.btn_history = create_nav_btn("Historial\nVentas", "resource/sales_history.png", side_layout, self.nav_group)
        self.btn_expenses = create_nav_btn("Gastos", "resource/expenses.png", side_layout, self.nav_group)

        # ===== Stack Side Panel =====
        self.stack = QStackedWidget()
        
        side_container.setGraphicsEffect(black_shadow(30, 10, 0))

        main_layout.addWidget(side_container)
        main_layout.addWidget(self.stack)
        
    def add_page(self, widget):
        self.stack.addWidget(widget)
    
    def set_page(self, widget):
        self.stack.setCurrentWidget(widget)
    
    def set_default_page(self, widget, button):
        self.set_page(widget)
        button.setChecked(True) 