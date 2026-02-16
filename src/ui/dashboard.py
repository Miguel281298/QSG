from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout,
                             QVBoxLayout, QPushButton, QStackedWidget, QToolButton)
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QSize, Qt

from ventas import Ventas
from miembros import Miembros
from productos import Productos

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSG - Sistema de Ventas")

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal horizontal
        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)

        # 🔹 MENÚ IZQUIERDO
        menu_layout = QVBoxLayout()
        menu_layout.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        
        self.btn_ventas = QToolButton()
        self.btn_ventas.setText("Ventas")
        self.btn_ventas.setIcon(QIcon("/Users/miguel/Downloads/Entornos/QSG/resource/ventas.ico"))
        self.btn_ventas.setIconSize(QSize(100, 100))
        self.btn_ventas.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_ventas.setStyleSheet("""
            QToolButton {
                font-size: 18px;
                font-weight: bold;
                border: none;
                padding: 10px;
                background-color: transparent;
            }
            QToolButton:hover {
                background-color: #000;
                border-radius: 8px;
            }
        """)
        
        self.btn_miembros = QToolButton()
        self.btn_miembros.setText("Miembros")
        self.btn_miembros.setIcon(QIcon("/Users/miguel/Downloads/Entornos/QSG/resource/miembros.ico"))
        self.btn_miembros.setIconSize(QSize(100, 100))
        self.btn_miembros.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_miembros.setStyleSheet("""
            QToolButton {
                font-size: 18px;
                font-weight: bold;
                border: none;
                padding: 10px;
                background-color: transparent;
            }
            QToolButton:hover {
                background-color: #000;
                border-radius: 8px;
            }
        """)
        
        self.btn_productos = QToolButton()
        self.btn_productos.setText("Productos")
        self.btn_productos.setIcon(QIcon("/Users/miguel/Downloads/Entornos/QSG/resource/productos.ico"))
        self.btn_productos.setIconSize(QSize(100, 100))
        self.btn_productos.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.btn_productos.setStyleSheet("""
            QToolButton {
                font-size: 18px;
                font-weight: bold;
                border: none;
                padding: 10px;
                background-color: transparent;
            }
            QToolButton:hover {
                background-color: #000;
                border-radius: 8px;
            }
        """)

        menu_layout.addWidget(self.btn_ventas)
        menu_layout.addWidget(self.btn_miembros)
        menu_layout.addWidget(self.btn_productos)

        # 🔹 ÁREA DERECHA (STACK)
        self.stack = QStackedWidget()
        self.ventas = Ventas()
        self.miembros = Miembros()
        self.productos = Productos()

        self.stack.addWidget(self.ventas)
        self.stack.addWidget(self.miembros)
        self.stack.addWidget(self.productos)

        # Conectar botones
        self.btn_ventas.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_miembros.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.btn_productos.clicked.connect(lambda: self.stack.setCurrentIndex(2))

        # Agregar al layout principal
        main_layout.addLayout(menu_layout)
        main_layout.addWidget(self.stack)
