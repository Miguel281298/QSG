from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, QPushButton,
                              QMessageBox, QVBoxLayout, QHBoxLayout, QComboBox, QSpinBox)
from PyQt6.QtGui import QPixmap, QIntValidator
from PyQt6.QtCore import Qt
import sys

from utils import factory

class Sales(QWidget):
    def __init__(self):
        super().__init__()
        with open("src/views/styles.qss", "r") as file:
            self.setStyleSheet(file.read())

        self.membership_config = {
            "user_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese matrícula", "validator": QIntValidator(0, 9999)},
            "name": {"label": "Nombre", "widget": QLineEdit, "readonly": True, "placeholder": "Nombre"},
            "lastname": {"label": "Apellido", "widget": QLineEdit, "readonly": True, "placeholder": "Apellido"},
            "service": {"label": "Servicio", "widget": QLineEdit, "readonly": True, "placeholder": "Tipo de Servicio"},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_pay": {"text": "Registrar Pago", "widget": QPushButton, "enabled": False}
        }
        self.product_config = {
            "product": {"widget": QComboBox},
            "price": {"label": "Precio", "widget": QLineEdit, "readonly": True, "placeholder": "$ 0.00"},
            "stock": {"label": "Stock", "widget": QLineEdit, "readonly": True, "placeholder": "0"},
            "quantity": {"label": "Piezas", "widget": QSpinBox},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_sale": {"text": "Registrar Venta", "widget": QPushButton, "enabled": False}
        }

        self.membership_fields = {}
        self.product_fields = {} 

        self.initialize_ui()
        self.show()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(20)
        main_layout.addStretch()
        
        label_logo = QLabel()
        logo = QPixmap("resource/logo.png")
        label_logo.setPixmap(logo.scaled(350, 130, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))
        label_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        main_layout.addWidget(label_logo)
        
        panels_layout = QHBoxLayout()
        panels_layout.setSpacing(50)

        panels_layout.addWidget(factory.create_section("Membresías",
                                                    "membership-frame",
                                                    self.membership_config,
                                                    self.membership_fields))
        panels_layout.addWidget(factory.create_section("Productos",
                                                    "products-frame",
                                                    self.product_config,
                                                    self.product_fields))

        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()

        table_title = factory.create_label("Ventas del Día", "title-label")

        table_section.addWidget(table_title)
        table_section.addWidget(factory.create_sales_table())

        main_layout.addLayout(table_section)
        
        layout_footer = QHBoxLayout()
        layout_footer.addWidget(factory.create_footer(self))
        main_layout.addLayout(layout_footer)
        
        self.setup_connections()

        self.setLayout(main_layout)
        
    def setup_connections(self):
        self.membership_fields["user_id"].returnPressed.connect(self.search_member)
        self.membership_fields["user_id"].textEdited.connect(self.clean_membership_fields)
        self.membership_fields["btn_pay"].clicked.connect(self.register_membership_payment)
        
        self.product_fields["product"].currentTextChanged.connect(self.search_product)
        self.product_fields["quantity"].valueChanged.connect(self.update_total)
        self.product_fields["btn_sale"].clicked.connect(self.register_products_payment)

    def search_member(self):
        ''' Aquí va consulta para obtener datos del usuario. Por el se muestran 2 ejemplos'''
        if self.membership_fields["user_id"].text() == "1234":
            self.membership_fields["name"].setText("Juan")
            self.membership_fields["lastname"].setText("Pérez")
            self.membership_fields["service"].setText("General")
            self.membership_fields["total"].setText("$ 1200.00")
            self.membership_fields["btn_pay"].setEnabled(True)
        
        if self.membership_fields["user_id"].text() == "12":
            self.membership_fields["name"].setText("Manuel")
            self.membership_fields["lastname"].setText("Lopez")
            self.membership_fields["service"].setText("Estudiante")
            self.membership_fields["total"].setText("$ 2500.00")
            self.membership_fields["btn_pay"].setEnabled(True)

    def search_product(self):
        ''' Este IF es de Test para probar el llenado del producto 1
            Solo debe que aplicarse para el index 0'''
        if self.product_fields["product"].currentIndex() != 1:
            self.clean_product_fields()
            
        if self.product_fields["product"].currentText() == "Producto 1":
            ''' Aquí va consulta para obtener precio y stock del producto 
                Por el se muestra un ejemplo'''
            self.product_fields["price"].setText("$ 100.00")
            self.product_fields["stock"].setText("10")
            self.product_fields["quantity"].setReadOnly(False)
            self.product_fields["quantity"].setRange(1, int(self.product_fields["stock"].text()))
            self.product_fields["quantity"].setValue(1)
            self.product_fields["total"].setText(f"{self.product_fields['price'].text()}")
            self.product_fields["btn_sale"].setEnabled(True)
        
    def update_total(self):
        if self.product_fields["quantity"].value() != 0:
            precio = float(self.product_fields["price"].text().replace("$", "").strip())
            cantidad = int(self.product_fields["quantity"].value())
            total = precio * cantidad
            self.product_fields["total"].setText(f"$ {total:.2f}")
    
    def clean_membership_fields(self):
        for field in self.membership_fields.values():
            if isinstance(field, QPushButton):
                field.setEnabled(False)
            elif field.isReadOnly():
                field.setText("")
    
    def clean_product_fields(self):
        for field in self.product_fields.values():
            if isinstance(field, QLineEdit):
                field.setText("")
            elif isinstance(field, QSpinBox):
                field.setRange(0, 0)
            elif isinstance(field, QPushButton):
                field.setEnabled(False)
        
    def register_membership_payment(self):
        try:
            ''' Aquí va consulta para guardar el pago en la base de datos '''
            QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
            self.membership_fields["user_id"].setText("")
            self.clean_membership_fields()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")

    def register_products_payment(self):
        try:
            ''' Aquí va consulta para guardar el pago en la base de datos '''
            QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
            self.product_fields["product"].setCurrentIndex(0)
            self.clean_product_fields()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventas = Sales()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion