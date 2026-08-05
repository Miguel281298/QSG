from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget, QButtonGroup, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

from utils.components import create_nav_btn
from utils.effects import black_shadow
from utils.resources import load_stylesheet, resource_path

class Dashboard(QMainWindow):
    def __init__(self, role):
        super().__init__()
        self.role = role
        self.dark_mode = False
        self.setWindowTitle("QSG - Sistema de Ventas")
        self.setWindowIcon(QIcon(str(resource_path("logo.ico"))))

        self.style_light = load_stylesheet("light.qss")
        self.style_dark = load_stylesheet("dark.qss")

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
        self.btn_sales = create_nav_btn("Ventas", "sales.png", side_layout, self.nav_group)
        self.btn_members = create_nav_btn("Miembros", "members.png", side_layout, self.nav_group)
        self.btn_products = create_nav_btn("Productos", "products.png", side_layout, self.nav_group)

        self.btn_admin = None
        if self.role == "admin":
            self.btn_admin = create_nav_btn("Admin", "admin.png", side_layout, self.nav_group)

        self.btn_modes = create_nav_btn("Temas", "modes.png", side_layout, checkable=False)
        self.btn_logout = create_nav_btn("Salir", "close_session.png", side_layout, checkable=False)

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

    def set_dark_mode(self, is_dark):
        self.dark_mode = is_dark
        if self.dark_mode:
            self.setStyleSheet(self.style_dark)
        else:
            self.setStyleSheet(self.style_light)

    def ask_logout_confirmation(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("Cerrar sesión")
        msg.setText("¿Seguro que quieres cerrar sesión?")
        msg.setIcon(QMessageBox.Icon.Question)
        msg.addButton("No", QMessageBox.ButtonRole.NoRole)
        btn_yes = msg.addButton("Sí", QMessageBox.ButtonRole.YesRole)
        msg.exec()
        return msg.clickedButton() == btn_yes
