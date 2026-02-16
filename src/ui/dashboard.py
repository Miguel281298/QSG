from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QPushButton, QStackedWidget
)

from ventas import Ventas
from inventario import Inventario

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
        btn_ventas = QPushButton("Ventas")
        btn_inventario = QPushButton("Inventario")

        menu_layout.addWidget(btn_ventas)
        menu_layout.addWidget(btn_inventario)

        # 🔹 ÁREA DERECHA (STACK)
        self.stack = QStackedWidget()
        self.ventas_page = Ventas()
        self.inventario_page = Inventario()

        self.stack.addWidget(self.ventas_page)
        self.stack.addWidget(self.inventario_page)

        # Conectar botones
        btn_ventas.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        btn_inventario.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        # Agregar al layout principal
        main_layout.addLayout(menu_layout)
        main_layout.addWidget(self.stack)
