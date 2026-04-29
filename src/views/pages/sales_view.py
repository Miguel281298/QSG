from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QComboBox, QSpinBox)
from PyQt6.QtGui import QIntValidator

from utils.builders import *

class Sales(QWidget):
    def __init__(self):
        super().__init__()
        self.membership_config = {
            "member_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese la matrícula", "validator": QIntValidator(0, 9999)},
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
        self.sales_table = create_table(["Concepto", "Cantidad", "Precio", "Total"], 225)
        table_section.addWidget(self.sales_table)

        main_layout.addLayout(table_section)
        
        layout_footer = QHBoxLayout()
        
        self.total_label = create_label("", "form-label total")
        layout_footer.addWidget(create_footer(self.total_label))
        main_layout.addLayout(layout_footer)

        self.setLayout(main_layout)
    
    def update_daily_total(self, total):
        self.total_label.setText(f"Total: ${total:.2f}")
    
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

    def update_subtotal_label(self, total):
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