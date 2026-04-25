from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QComboBox, QSpinBox)
from PyQt6.QtGui import QIntValidator

from utils.builders import *

class Sales(QWidget):
    def __init__(self):
        super().__init__()
        self.membership_config = {
            "member_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese matrícula", "validator": QIntValidator(0, 9999)},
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

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(20)
        main_layout.addStretch()
        
        logo = create_image(350, 130, "resource/logo.png")
        
        main_layout.addWidget(logo)
        
        panels_layout = QHBoxLayout()
        panels_layout.setSpacing(50)

        panels_layout.addWidget(create_section("Membresías",
                                                    "membership-frame",
                                                    self.membership_config,
                                                    self.membership_fields))
        panels_layout.addWidget(create_section("Productos",
                                                    "products-frame",
                                                    self.product_config,
                                                    self.product_fields))

        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()

        table_title = create_label("Ventas del Día", "title-label")

        table_section.addWidget(table_title)
        table_section.addWidget(create_sales_table())

        main_layout.addLayout(table_section)
        
        layout_footer = QHBoxLayout()
        
        self.total_label = create_label("Total: $0.00", "form-label total")
        layout_footer.addWidget(create_footer(self.total_label))
        main_layout.addLayout(layout_footer)

        self.setLayout(main_layout)
        
    # def update_total(self):
    #     if self.product_fields["quantity"].value() > 0:
    #         precio = float(self.product_fields["price"].text().replace("$", "").strip())
    #         cantidad = int(self.product_fields["quantity"].value())
    #         total = precio * cantidad
    #         self.product_fields["total"].setText(f"$ {total:.2f}")
        
    # def register_membership_payment(self):
    #     try:
    #         ''' Aquí va consulta para guardar el pago en la base de datos '''
    #         QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
    #         self.membership_fields["user_id"].setText("")
    #         self.clean_membership_fields()
    #     except Exception as e:
    #         QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")

    # def register_products_payment(self):
    #     try:
    #         ''' Aquí va consulta para guardar el pago en la base de datos '''
    #         QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
    #         self.product_fields["product"].setCurrentIndex(0)
    #         self.clean_product_fields()
    #     except Exception as e:
    #         QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")
    
    def display_member(self, member):
        self.membership_fields["name"].setText(member["name"])
        self.membership_fields["lastname"].setText(member["lastname"])
        self.membership_fields["service"].setText(member["service"])
        self.membership_fields["total"].setText(f"$ {member["price"]:.2f}")
        self.membership_fields["btn_pay"].setEnabled(True)

    def display_product(self, product):
        self.product_fields["price"].setText(f"$ {product.price:.2f}")
        self.product_fields["stock"].setText(str(product.stock))
        self.product_fields["quantity"].setRange(min(1, product.stock), product.stock)
        self.product_fields["quantity"].setValue(min(1, product.stock))
        self.product_fields["btn_sale"].setEnabled(True)
        self.product_fields["total"].setText(f"$ {product.total:.2f}")

    def update_total_label(self, total):
        self.product_fields["total"].setText(f"$ {total:.2f}")

    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)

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