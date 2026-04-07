from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QToolButton, QButtonGroup,
                             QGraphicsDropShadowEffect, QMessageBox)
from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import QSize, Qt

from .sales import Sales
from .members import Members
from .products import Products
from .admin import Admin

class Dashboard(QMainWindow):
    def __init__(self, user=None, login_window=None):
        super().__init__()
        self.user = user
        self.login_window = login_window
        self.dark_mode = False
        self.setWindowTitle("QSG - Sistema de Ventas")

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

        side_layout = QVBoxLayout()
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(0)
        side_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        side_container.setLayout(side_layout)
        side_container.setFixedWidth(100)

        # ===== Navegation Group =====
        self.nav_group = QButtonGroup()
        self.nav_group.setExclusive(True)
        
        # Create navegation buttons
        self.btn_sales = self.create_nav_btn("Ventas", "resource/sales.png")
        self.btn_members = self.create_nav_btn("Miembros", "resource/members.png")
        self.btn_products = self.create_nav_btn("Productos", "resource/products.png")
        
        for btn in [self.btn_sales, self.btn_members, self.btn_products]:
            side_layout.addWidget(btn)
            self.nav_group.addButton(btn)
            
        # ===== Admin Button =====
        self.btn_admin = None
        if self.user == "admin":
            self.btn_admin = self.create_nav_btn("Admin", "resource/admin.png")
            side_layout.addWidget(self.btn_admin)
            self.nav_group.addButton(self.btn_admin)

        # ===== Themes Button =====
        self.btn_modes = QToolButton()
        self.btn_modes.setText("Temas")
        self.btn_modes.setIcon(QIcon("resource/modes.png"))
        self.btn_modes.setIconSize(QSize(100, 100))
        self.btn_modes.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_modes.setProperty("class", "btn-option")
        self.btn_modes.clicked.connect(self.toggle_theme)
        side_layout.addWidget(self.btn_modes)
        
        # ===== Logout Button =====
        self.btn_logout = QToolButton()
        self.btn_logout.setText("Salir")
        self.btn_logout.setIcon(QIcon("resource/close_session.png"))
        self.btn_logout.setIconSize(QSize(100, 100))
        self.btn_logout.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_logout.setProperty("class", "btn-option")
        self.btn_logout.clicked.connect(self.logout)
        side_layout.addWidget(self.btn_logout)

        # ===== Config Actions Side Panel =====
        self.stack = QStackedWidget()
        self.page_sales = Sales()
        self.page_members = Members()
        self.page_products = Products()

        self.stack.addWidget(self.page_sales)
        self.stack.addWidget(self.page_members)
        self.stack.addWidget(self.page_products)

        # ===== Navegation Connections =====
        self.btn_sales.clicked.connect(lambda: self.stack.setCurrentWidget(self.page_sales))
        self.btn_members.clicked.connect(lambda: self.stack.setCurrentWidget(self.page_members))
        self.btn_products.clicked.connect(lambda: self.stack.setCurrentWidget(self.page_products))
        if self.btn_admin:
            self.page_admin = Admin()
            self.stack.addWidget(self.page_admin)
            self.btn_admin.clicked.connect(lambda: self.stack.setCurrentWidget(self.page_admin))

        self.btn_sales.setChecked(True)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(10)
        shadow.setYOffset(0)
        shadow.setColor(QColor(0, 0, 0, 150))
        
        side_container.setGraphicsEffect(shadow)

        main_layout.addWidget(side_container)
        main_layout.addWidget(self.stack)
        
    def create_nav_btn(self, text, icon_path):
        btn = QToolButton()
        btn.setText(text)
        btn.setIcon(QIcon(icon_path))
        btn.setIconSize(QSize(100, 100))
        btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        btn.setProperty("class", "btn-option")
        btn.setCheckable(True)
        return btn

    def toggle_theme(self):
        if self.dark_mode:
            self.setStyleSheet(open("src/views/styles.qss").read())
            self.dark_mode = False
        else:
            """ Como aun no esta implementado el tema oscuro, solo se cambia el color de fondo """
            self.setStyleSheet("QWidget{ background-color: black; }")
            # self.setStyleSheet(open("dark_style.qss").read())
            self.dark_mode = True
    
    def logout(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("Cerrar sesión")
        msg.setText("¿Seguro que quieres cerrar sesión?")
        msg.setIcon(QMessageBox.Icon.Question)
        
        msg.addButton("No", QMessageBox.ButtonRole.NoRole)
        btn_si = msg.addButton("Sí", QMessageBox.ButtonRole.YesRole)

        msg.exec()

        if msg.clickedButton() == btn_si:
            if self.login_window:
                self.login_window.user_input.clear()
                self.login_window.password_input.clear()
                self.login_window.show()
            self.close()