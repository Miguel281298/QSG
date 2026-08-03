from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout, QComboBox, QSpinBox)
from PyQt6.QtGui import QIntValidator

from utils.builders import *
from utils.components import create_button

class Sales(QWidget):
    def __init__(self):
        super().__init__()
        self.membership_config = {
            "member_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese la matrícula", "validator": QIntValidator(0, 9999)},
            "name": {"label": "Nombre", "widget": QLineEdit, "readonly": True, "placeholder": "Nombre"},
            "lastname": {"label": "Apellido", "widget": QLineEdit, "readonly": True, "placeholder": "Apellido"},
            "service": {"label": "Servicio", "widget": QLineEdit, "readonly": True, "placeholder": "Tipo de Servicio"},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_pay": {"text": "Registrar Pago", "widget": QPushButton, "enabled": False},
            "btn_add": {"text": "+", "widget": QPushButton, "enabled": False, "class": "btn-add"}
        }
        self.product_config = {
            "product": {"widget": QComboBox},
            "price": {"label": "Precio", "widget": QLineEdit, "readonly": True, "placeholder": "$ 0.00"},
            "stock": {"label": "Stock", "widget": QLineEdit, "readonly": True, "placeholder": "0"},
            "quantity": {"label": "Piezas", "widget": QSpinBox},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_add": {"text": "+", "widget": QPushButton, "enabled": False, "class": "btn-add"},
            "btn_sale": {"text": "Registrar Venta", "widget": QPushButton, "enabled": False}
        }

        self.membership_fields = {}
        self.product_fields = {} 
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        main_layout.setSpacing(15)
        
        logo = create_image(350, 130, "resource/logo.png")
        main_layout.addWidget(logo)
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section("Membresías",
                                                    "membership-frame",
                                                    self.membership_config,
                                                    self.membership_fields))
        
        layout_buttons = QVBoxLayout()
        layout_buttons.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout_buttons.setSpacing(15)
        
        self.btn_cancel = create_button("Vacíar Carrito", "btn-cart", False)
        self.btn_remove = create_button("-", "btn-cart btn-remove", False)
        self.btn_charge = create_button("Cobrar", "btn-cart btn-charge", False)
        
        layout_buttons.addWidget(self.btn_cancel)
        layout_buttons.addWidget(self.btn_remove, 0, Qt.AlignmentFlag.AlignCenter)
        layout_buttons.addWidget(self.btn_charge)
        
        panels_layout.addLayout(layout_buttons)
        
        panels_layout.addWidget(create_section("Productos",
                                                    "products-frame",
                                                    self.product_config,
                                                    self.product_fields))
        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()
        table_section.setSpacing(0)

        self.table_title = create_label("Ventas del Día", "title-label")
        table_section.addWidget(self.table_title)
        self.sales_table = create_table(["Concepto", "Cantidad", "Precio", "Total"], 225)
        table_section.addWidget(self.sales_table)
        main_layout.addLayout(table_section)
        
        layout_footer = QHBoxLayout()
        
        self.total_label = create_label("", "form-label total")
        layout_footer.addWidget(create_footer(self.total_label))
        main_layout.addLayout(layout_footer)
        
        main_layout.addStretch()

        self.setLayout(main_layout)
    
    def update_total(self, total):
        self.total_label.setText(f"Total: ${total:.2f}")
    
    def display_member(self, member, mode_cart):
        self.membership_fields["name"].setText(member.name)
        self.membership_fields["lastname"].setText(member.lastname)
        self.membership_fields["service"].setText(member.service)
        self.membership_fields["total"].setText(f"$ {member.price:.2f}")
        if not mode_cart:
            self.membership_fields["btn_pay"].setEnabled(True)
        self.membership_fields["btn_add"].setEnabled(True)

    def display_product(self, product, mode_cart):
        self.product_fields["price"].setText(f"$ {product.price:.2f}")
        if product.id == 1:
            self.product_fields["stock"].setText("N/A")
            self.product_fields["quantity"].setRange(1, 25)
        else:
            self.product_fields["stock"].setText(str(product.stock))
            self.product_fields["quantity"].setRange(min(1, product.stock), product.stock)
        self.product_fields["quantity"].setValue(min(1, product.stock))
        if not mode_cart:
            self.product_fields["btn_sale"].setEnabled(True)
        self.product_fields["btn_add"].setEnabled(True)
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