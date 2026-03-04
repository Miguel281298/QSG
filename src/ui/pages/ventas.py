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
        
        # Title of membership section
        membresia_section = QLabel("Membresias", self)
        membresia_section.setAlignment(Qt.AlignmentFlag.AlignCenter)
        membresia_section.setProperty("class", "label-title")
        
        # Members Data
        id_user_label = QLabel("Matricula", self)
        id_user_label.setFixedWidth(90)
        id_user_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        id_user_label.setProperty("class", "label-form")
        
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
        
        self.member_fields = {
            "id_user": QLineEdit(self),
            "user_name": QLineEdit(self),
            "user_lastname": QLineEdit(self),
            "service": QLineEdit(self),
            "total": QLineEdit(self)
        }
        
        for fiel in self.member_fields.values():
            fiel.setProperty("class", "input-form")
        
        self.member_fields["id_user"].setValidator(QIntValidator(0, 9999, self))
        self.member_fields["id_user"].setPlaceholderText("Matricula")
        self.member_fields["id_user"].setFixedWidth(100)
        self.member_fields["id_user"].editingFinished.connect(self.register_membership_payment)
        
        for key in ["user_name", "user_lastname", "service", "total"]:
            self.member_fields[key].setReadOnly(True)
            self.member_fields[key].setMaximumWidth(200)
        
        self.button_membership_payment = QPushButton("Registrar Pago", self)
        self.button_membership_payment.setFixedWidth(175)
        self.button_membership_payment.setProperty("class", "btn-register")
        self.button_membership_payment.setCursor(Qt.CursorShape.PointingHandCursor)
        """Agregar conexión con el botón"""
        
        title_layout_1 = QHBoxLayout()
        v_layout_1 = QHBoxLayout()
        v_layout_2 = QHBoxLayout()
        
        title_layout_1.addWidget(membresia_section)
        
        v_layout_1.addWidget(id_user_label)
        v_layout_1.addWidget(user_name_label)
        v_layout_1.addWidget(user_lastname_label)
        v_layout_1.addWidget(service_label)
        v_layout_1.addWidget(total_1_label)
        
        v_layout_2.addWidget(self.member_fields["id_user"])
        v_layout_2.addWidget(self.member_fields["user_name"])
        v_layout_2.addWidget(self.member_fields["user_lastname"])
        v_layout_2.addWidget(self.member_fields["service"])
        v_layout_2.addWidget(self.member_fields["total"])
        
        layout_form.addLayout(title_layout_1)
        layout_form.addLayout(v_layout_1)
        layout_form.addLayout(v_layout_2)
        layout_form.addWidget(self.button_membership_payment)
        
        # Title of products section
        products_section = QLabel("Productos", self)
        products_section.setAlignment(Qt.AlignmentFlag.AlignCenter)
        products_section.setProperty("class", "label-title")
        
        # Products Data
        products_label = QLabel("Productos", self)
        products_label.setFixedWidth(300)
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
        total_2_label.setMaximumWidth(147)
        total_2_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        total_2_label.setProperty("class", "label-form")
        
        self.product_fields = {
            "selector": QComboBox(self),
            "price": QLineEdit(self),
            "stock": QLineEdit(self),
            "quantity": QSpinBox(self),
            "total": QLineEdit(self)
        }
        
        for field in self.product_fields.values():
            field.setProperty("class", "input-form")
        
        self.product_fields["selector"].addItems(["Seleccionar producto", "Producto 1", "Producto 2", "Producto 3"])  # Ejemplo de productos
        self.product_fields["selector"].setCurrentIndex(0)
        self.product_fields["selector"].setFixedWidth(300)
        
        for key in ["price", "stock", "total"]:
            self.product_fields[key].setReadOnly(True)
            
        for key in ["price", "stock", "quantity", "total"]:
            self.product_fields[key].setMaximumWidth(147)
        
        self.product_fields["price"].setText("$ 5000.00")
        
        register_2_button = QPushButton("Registrar Pago", self)
        register_2_button.setFixedWidth(175)
        register_2_button.setProperty("class", "btn-register")
        register_2_button.setCursor(Qt.CursorShape.PointingHandCursor)
        """Agregar conexión con el botón"""
        
        title_layout_2 = QHBoxLayout()
        v_layout_3 = QHBoxLayout()
        v_layout_4 = QHBoxLayout()
        
        title_layout_2.addWidget(products_section)
        
        v_layout_3.addWidget(products_label)
        v_layout_3.addWidget(price_label)
        v_layout_3.addWidget(stock_label)
        v_layout_3.addWidget(quantity_label)
        v_layout_3.addWidget(total_2_label)
        
        v_layout_4.addWidget(self.product_fields["selector"])
        v_layout_4.addWidget(self.product_fields["price"])
        v_layout_4.addWidget(self.product_fields["stock"])
        v_layout_4.addWidget(self.product_fields["quantity"])
        v_layout_4.addWidget(self.product_fields["total"])
        
        layout_form.addLayout(title_layout_2)
        layout_form.addLayout(v_layout_3)
        layout_form.addLayout(v_layout_4)
        layout_form.addWidget(register_2_button)
        
        self.setLayout(layout_form)
        
    def register_membership_payment(self):
        if self.member_fields["id_user"].text() == "1234":  # Ejemplo de matrícula válida
            self.member_fields["user_name"].setText("Juan")
            self.member_fields["user_lastname"].setText("Pérez")
            self.member_fields["service"].setText("General")
            self.member_fields["total"].setText("$ 1200.00")
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventas = Ventas()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion