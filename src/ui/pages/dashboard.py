from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QToolButton, QButtonGroup,
                             QGraphicsDropShadowEffect)
from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import QSize, Qt

from .sales import Sales
from .members import Members
from .products import Products

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSG - Sistema de Ventas")

        # ===== Widget central =====
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal horizontal
        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        main_layout.setContentsMargins(0, 0, 10, 0)
        main_layout.setSpacing(20)

        # ===== Panel Izquierdo (contenedor real) =====
        side_container = QWidget()
        side_container.setObjectName("sidePanel")

        side_layout = QVBoxLayout()
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(0)
        side_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        side_container.setLayout(side_layout)
        side_container.setFixedWidth(100)

        # ===== Botones =====
        self.btn_sales = QToolButton()
        self.btn_sales.setText("Ventas")
        self.btn_sales.setIcon(QIcon("resource/sales.png"))
        self.btn_sales.setIconSize(QSize(100, 100))
        self.btn_sales.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_sales.setProperty("class", "btn-option")
        self.btn_sales.setCheckable(True)

        self.btn_members = QToolButton()
        self.btn_members.setText("Miembros")
        self.btn_members.setIcon(QIcon("resource/members.png"))
        self.btn_members.setIconSize(QSize(100, 100))
        self.btn_members.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_members.setProperty("class", "btn-option")
        self.btn_members.setCheckable(True)

        self.btn_products = QToolButton()
        self.btn_products.setText("Productos")
        self.btn_products.setIcon(QIcon("resource/products.png"))
        self.btn_products.setIconSize(QSize(100, 100))
        self.btn_products.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_products.setProperty("class", "btn-option")
        self.btn_products.setCheckable(True)

        # ===== Grupo exclusivo =====
        self.group = QButtonGroup()
        self.group.setExclusive(True)
        self.group.addButton(self.btn_sales)
        self.group.addButton(self.btn_members)
        self.group.addButton(self.btn_products)

        # Activar primero por defecto
        self.btn_sales.setChecked(True)

        # Agregar botones al panel
        side_layout.addWidget(self.btn_sales)
        side_layout.addWidget(self.btn_members)
        side_layout.addWidget(self.btn_products)

        # ===== Panel Derecho (Stack) =====
        self.stack = QStackedWidget()

        self.sales = Sales()
        self.members = Members()
        self.products = Products()

        self.stack.addWidget(self.sales)
        self.stack.addWidget(self.members)
        self.stack.addWidget(self.products)

        # ===== Conexiones =====
        self.btn_sales.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_members.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.btn_products.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(10)
        shadow.setYOffset(0)
        shadow.setColor(QColor(0, 0, 0, 150))
        
        side_container.setGraphicsEffect(shadow)

        # ===== Agregar al layout principal =====
        main_layout.addWidget(side_container)
        main_layout.addWidget(self.stack)
