from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QToolButton, QButtonGroup,
                             QGraphicsDropShadowEffect)
from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import QSize, Qt

from .ventas import Ventas
from .miembros import Miembros
from .productos import Productos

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
        self.btn_ventas = QToolButton()
        self.btn_ventas.setText("Ventas")
        self.btn_ventas.setIcon(QIcon("resource/ventas.png"))
        self.btn_ventas.setIconSize(QSize(100, 100))
        self.btn_ventas.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_ventas.setProperty("class", "btn-opcion")
        self.btn_ventas.setCheckable(True)

        self.btn_miembros = QToolButton()
        self.btn_miembros.setText("Miembros")
        self.btn_miembros.setIcon(QIcon("resource/miembros.png"))
        self.btn_miembros.setIconSize(QSize(100, 100))
        self.btn_miembros.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_miembros.setProperty("class", "btn-opcion")
        self.btn_miembros.setCheckable(True)

        self.btn_productos = QToolButton()
        self.btn_productos.setText("Productos")
        self.btn_productos.setIcon(QIcon("resource/productos.png"))
        self.btn_productos.setIconSize(QSize(100, 100))
        self.btn_productos.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_productos.setProperty("class", "btn-opcion")
        self.btn_productos.setCheckable(True)

        # ===== Grupo exclusivo =====
        self.group = QButtonGroup()
        self.group.setExclusive(True)
        self.group.addButton(self.btn_ventas)
        self.group.addButton(self.btn_miembros)
        self.group.addButton(self.btn_productos)

        # Activar primero por defecto
        self.btn_ventas.setChecked(True)

        # Agregar botones al panel
        side_layout.addWidget(self.btn_ventas)
        side_layout.addWidget(self.btn_miembros)
        side_layout.addWidget(self.btn_productos)

        # ===== Panel Derecho (Stack) =====
        self.stack = QStackedWidget()

        self.ventas = Ventas()
        self.miembros = Miembros()
        self.productos = Productos()

        self.stack.addWidget(self.ventas)
        self.stack.addWidget(self.miembros)
        self.stack.addWidget(self.productos)

        # ===== Conexiones =====
        self.btn_ventas.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_miembros.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.btn_productos.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(10)
        shadow.setYOffset(0)
        shadow.setColor(QColor(0, 0, 0, 150))
        
        side_container.setGraphicsEffect(shadow)

        # ===== Agregar al layout principal =====
        main_layout.addWidget(side_container)
        main_layout.addWidget(self.stack)
