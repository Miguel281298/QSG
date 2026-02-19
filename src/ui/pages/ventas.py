from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, QPushButton,
                              QMessageBox, QVBoxLayout, QHBoxLayout,
                              QComboBox, QTableWidget, QTableWidgetItem, QSpinBox)
from PyQt6.QtGui import QFont, QPixmap, QIntValidator
from PyQt6.QtCore import Qt
import sys

class Ventas(QWidget):
    def __init__(self):
        super().__init__()
        with open("src/styles.qss", "r") as file:
            self.setStyleSheet(file.read())
        self.generate_form()
        self.show()
    
    def generate_form(self):
        
        layout_form = QVBoxLayout()
        layout_form.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        membresia_section = QLabel("Membresias", self)
        membresia_section.setAlignment(Qt.AlignmentFlag.AlignCenter)
        membresia_section.setProperty("class", "label-title")
        
        register_label = QLabel("Matricula", self)
        register_label.setFixedWidth(90)
        register_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        register_label.setProperty("class", "label-form")
        
        user_name_label = QLabel("Nombre", self)
        user_name_label.setMaximumWidth(200)
        user_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        user_name_label.setProperty("class", "label-form")
        
        user_lastname_label = QLabel("Apellido", self)
        user_lastname_label.setMaximumWidth(200)
        user_lastname_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        user_lastname_label.setProperty("class", "label-form")
        
        service_label = QLabel("Servicio", self)
        service_label.setMaximumWidth(200)
        service_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        service_label.setProperty("class", "label-form")
        
        total_1_label = QLabel("Total", self)
        total_1_label.setMaximumWidth(200)
        total_1_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        total_1_label.setProperty("class", "label-form")
        
        register_input = QLineEdit(self)
        register_input.setValidator(QIntValidator(0, 9999, self))
        register_input.setPlaceholderText("Matricula")
        register_input.setFixedWidth(90)
        register_input.setProperty("class", "input-form")
        
        user_name_input = QLineEdit(self)
        user_name_input.setReadOnly(True)
        user_name_input.setMaximumWidth(200)
        user_name_input.setProperty("class", "input-form")
        
        user_lastname_input = QLineEdit(self)
        user_lastname_input.setReadOnly(True)
        user_lastname_input.setMaximumWidth(200)
        user_lastname_input.setProperty("class", "input-form")
        
        service_input = QLineEdit(self)
        service_input.setReadOnly(True)
        service_input.setMaximumWidth(200)
        service_input.setProperty("class", "input-form")
        
        total_1_input = QLineEdit(self)
        total_1_input.setReadOnly(True)
        total_1_input.setMaximumWidth(200)
        total_1_input.setProperty("class", "input-form")
        
        register_1_button = QPushButton("Registrar Pago", self)
        register_1_button.setFixedWidth(175)
        register_1_button.setProperty("class", "btn-register")
        register_1_button.setCursor(Qt.CursorShape.PointingHandCursor)
        
        title_layout_1 = QHBoxLayout()
        title_layout_2 = QHBoxLayout()
        v_layout_1 = QHBoxLayout()
        v_layout_2 = QHBoxLayout()
        v_layout_3 = QHBoxLayout()
        v_layout_4 = QHBoxLayout()
        
        title_layout_1.addWidget(membresia_section)
        
        v_layout_1.addWidget(register_label)
        v_layout_1.addWidget(user_name_label)
        v_layout_1.addWidget(user_lastname_label)
        v_layout_1.addWidget(service_label)
        v_layout_1.addWidget(total_1_label)
        
        v_layout_2.addWidget(register_input)
        v_layout_2.addWidget(user_name_input)
        v_layout_2.addWidget(user_lastname_input)
        v_layout_2.addWidget(service_input)
        v_layout_2.addWidget(total_1_input)
        
        layout_form.addLayout(title_layout_1)
        layout_form.addLayout(v_layout_1)
        layout_form.addLayout(v_layout_2)
        layout_form.addWidget(register_1_button)
        
        products_section = QLabel("Productos", self)
        products_section.setAlignment(Qt.AlignmentFlag.AlignCenter)
        products_section.setProperty("class", "label-title")
        
        self.setLayout(layout_form)
        #register_1_button.clicked.connect(self.register_1)
        
        
        
        products_label = QLabel("Productos", self)
        products_label.setFixedWidth(250)
        products_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        products_label.setProperty("class", "label-form")
        
        price_label = QLabel("Precio", self)
        price_label.setMaximumWidth(147)
        price_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        price_label.setProperty("class", "label-form")
        
        stock_label = QLabel("Stock", self)
        stock_label.setMaximumWidth(147)
        stock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        stock_label.setProperty("class", "label-form")
        
        quantity_label = QLabel("Piezas", self)
        quantity_label.setMaximumWidth(147)
        quantity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        quantity_label.setProperty("class", "label-form")
        
        total_2_label = QLabel("Total", self)
        total_2_label.setMaximumWidth(200)
        total_2_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        total_2_label.setProperty("class", "label-form")
        
        products_input = QComboBox(self)
        products_input.addItems(["Producto 1", "Producto 2", "Producto 3"])  # Ejemplo de productos
        products_input.setPlaceholderText("Seleccionar producto")
        products_input.setFixedWidth(250)
        products_input.setProperty("class", "input-form")
        
        price_input = QLineEdit(self)
        price_input.setReadOnly(True)
        price_input.setMaximumWidth(147)
        price_input.setProperty("class", "input-form")
        
        stock_input = QLineEdit(self)
        stock_input.setReadOnly(True)
        stock_input.setMaximumWidth(147)
        stock_input.setProperty("class", "input-form")
        
        quantity_input = QSpinBox(self)
        quantity_input.setMaximumWidth(147)
        quantity_input.setProperty("class", "input-form")
        
        total_2_input = QLineEdit(self)
        total_2_input.setReadOnly(True)
        total_2_input.setMaximumWidth(200)
        total_2_input.setProperty("class", "input-form")
        
        register_2_button = QPushButton("Registrar Pago", self)
        register_2_button.setFixedWidth(175)
        register_2_button.setProperty("class", "btn-register")
        register_2_button.setCursor(Qt.CursorShape.PointingHandCursor)
        
        title_layout_2.addWidget(products_section)
        
        v_layout_3.addWidget(products_label)
        v_layout_3.addWidget(price_label)
        v_layout_3.addWidget(stock_label)
        v_layout_3.addWidget(quantity_label)
        v_layout_3.addWidget(total_2_label)
        
        v_layout_4.addWidget(products_input)
        v_layout_4.addWidget(price_input)
        v_layout_4.addWidget(stock_input)
        v_layout_4.addWidget(quantity_input)
        v_layout_4.addWidget(total_2_input)
        
        layout_form.addLayout(title_layout_2)
        layout_form.addLayout(v_layout_3)
        layout_form.addLayout(v_layout_4)
        
        layout_form.addWidget(register_2_button)
        
        self.setLayout(layout_form)
        #register_2_button.clicked.connect(self.register_2)
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventas = Ventas()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion