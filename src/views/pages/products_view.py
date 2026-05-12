from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QComboBox)
from PyQt6.QtGui import QColor, QRegularExpressionValidator
from PyQt6.QtCore import QRegularExpression

from utils.builders import *

class Products(QWidget):
    def __init__(self):
        super().__init__()  
        self.product_config = {
            "name": {"label": "Nombre", "widget": QLineEdit, "placeholder": "Ingrese el nombre"},
            "type": {"widget": QComboBox},
            "price": {"label": "Precio", "widget": QLineEdit, "placeholder": "Ingrese el precio", 
                      "validator": QRegularExpressionValidator(QRegularExpression(r"^[0-9]+(\.[0-9]{1,2})?$"))},
            "stock": {"label": "Stock", "widget": QLineEdit, "placeholder": "Piezas disponibles", 
                      "validator": QRegularExpressionValidator(QRegularExpression(r"^[0-9]+$"))},
            "btn_register": {"text": "Registrar", "widget": QPushButton},
            "btn_cancel": {"text": "Cancelar", "widget": QPushButton}
        }
        self.search_config = {
            "product_name": {"label": "Producto a buscar", "widget": QLineEdit, "placeholder": "Ingrese Nombre"},
            "btn_search": {"text": "Buscar", "widget": QPushButton}
        }

        self.product_fields = {}
        self.search_fields = {}
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(30)
        # main_layout.addStretch()
        
        logo = create_image(350, 130, "resource/logo.png")
        
        main_layout.addWidget(logo)
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section("Registro de Producto",
                                               "product-frame",
                                               self.product_config,
                                               self.product_fields))

        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()
        table_section.setSpacing(0)

        table_title = create_label("Productos", "title-label")
        table_section.addWidget(table_title)
        table_section.addWidget(create_search_section("search-frame", self.search_config, self.search_fields))
        
        self.products_table = create_table(
            ["ID", "Nombre", "Precio", "Stock", "Editar", "Ocultar"],
            resize_mode=QHeaderView.ResizeMode.Stretch)
        header = self.products_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        table_section.addWidget(self.products_table)

        main_layout.addLayout(table_section)
        main_layout.addStretch()

        self.setLayout(main_layout)
        
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
            
    def clean_product_fields(self):
        for field in self.product_fields.values():
            if isinstance(field, QLineEdit):
                field.setText("")
            if isinstance(field, QComboBox):
                field.setCurrentIndex(0)
    
    def confirm_edition(self):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirmar Movimiento")
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setText("¿Estas seguro?")
        
        btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        btn_edit = msg_box.addButton("Editar", QMessageBox.ButtonRole.ActionRole)
        
        msg_box.exec()
        
        if msg_box.clickedButton() == btn_edit:
            return "edit"
        return "cancel"
    
    def update_row_data(self, row_index, data):
        # is_expired = str(data.expiration) == "Vencido"
        # color = QColor(255, 100, 100) if is_expired else QBrush()

        values = [data.id, data.name, f"${data.price:.2f}", f"{data.stock} unidades"]
        
        for col, val in enumerate(values):
            item = self.products_table.item(row_index, col)
            if item:
                item.setText(str(val))
                # item.setBackground(color)
        
        # column_icon = len(values)
        # icon_item = self.products_table.item(row_index, column_icon)
        # if icon_item:
        #     icon_item.setBackground(color)
        
    def search_product(self, text):
        search_text = text.lower()
        for row in range(self.products_table.rowCount()):
            match = False
            for column in [1]: 
                item = self.products_table.item(row, column)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.products_table.setRowHidden(row, not match) #  They hiden the rows that don't match the search text