from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout, QComboBox, QCheckBox)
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
            "quantity": {"label": "Stock", "widget": QLineEdit, "placeholder": "Piezas disponibles", "type": True, 
                      "validator": QRegularExpressionValidator(QRegularExpression(r"^[0-9]+$"))},
            "btn_register": {"text": "Registrar", "widget": QPushButton},
            "btn_cancel": {"text": "Cancelar", "widget": QPushButton}
        }
        self.search_config = {
            "item_data": {"label": "Producto a buscar", "widget": QLineEdit, "placeholder": "Tipo, Nombre"},
            "btn_search": {"text": "Buscar", "widget": QPushButton},
            "show_inactive": {"label": "Mostrar inactivos", "widget": QCheckBox}
        }

        self.product_fields = {}
        self.search_fields = {}
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        main_layout.setSpacing(20)
        
        logo = create_image(350, 130, "resource/logo.png")
        main_layout.addWidget(logo)
        
        self.title = create_label("Registro de Producto", "title-label")
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section(self.title,
                                               "product-frame",
                                               self.product_config,
                                               self.product_fields))
        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()
        table_section.setSpacing(0)

        table_title = create_label("Productos y Servicios", "title-label")
        table_section.addWidget(table_title)
        table_section.addWidget(create_search_section("search-frame", self.search_config, self.search_fields))
        
        self.products_table = create_table(
            ["Tipo", "Nombre", "Precio", "Stock / Cantidad", "Editar", "Desactivar"],
            resize_mode=QHeaderView.ResizeMode.ResizeToContents)
        header = self.products_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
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
                field.setEnabled(True)
                
    def edition_mode(self, kind):
        self.title.setText(f"Edición de {kind}")
        self.product_fields["btn_register"].setText("Editar")
        for field in self.product_fields.values():
            if not isinstance(field, QPushButton) and not isinstance(field, QLabel):
                field.setProperty("class", "editing")
                field.style().unpolish(field)
                field.style().polish(field)
    
    def registration_mode(self):
        self.title.setText("Registro de Producto")
        self.product_fields["btn_register"].setText("Registrar")
        for field in self.product_fields.values():
            if not isinstance(field, QPushButton) and not isinstance(field, QLabel):
                field.setProperty("class", "register")
                field.style().unpolish(field)
                field.style().polish(field)
    
    def confirm_edition(self):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirmar Movimiento")
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setText("¿Estas seguro?")
        
        btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        btn_edit = msg_box.addButton("Si", QMessageBox.ButtonRole.ActionRole)
        
        msg_box.exec()
        
        if msg_box.clickedButton() == btn_edit:
            return "edit"
        return "cancel"
    
    def update_row_data(self, row_index, values, empty=False):
        row_color = QColor(200, 50, 50) if empty else QBrush()
        font_color = QColor(255, 255, 255) if row_color == QBrush(QColor(200, 50, 50)) else QBrush()
        
        for col, val in enumerate(values):
            item = self.products_table.item(row_index, col)
            if item:
                item.setText(str(val))
                item.setBackground(row_color)
                item.setForeground(font_color)
        
        icon_columns = [len(values), len(values) + 1]
        for col in icon_columns:
            icon_item = self.products_table.item(row_index, col)
            if icon_item:
                icon_item.setBackground(row_color)
    
    def search_product(self, text, show_all=False):
        search_text = text.lower()
        show_all = self.search_fields["show_inactive"].isChecked()
        
        for row in range(self.products_table.rowCount()):
            item = self.products_table.item(row, 0)
            if not item:
                continue
                
            product = item.data(Qt.ItemDataRole.UserRole)
            is_active = product["status"]
                
            pass_active_filter = show_all or is_active == 1
            
            pass_search_filter = True
            if search_text:
                match = False
                for column in [0, 1]:
                    cell_item = self.products_table.item(row, column)
                    if cell_item and search_text in cell_item.text().lower():
                        match = True
                        break
                pass_search_filter = match
                
            should_hide = not (pass_active_filter and pass_search_filter)
            self.products_table.setRowHidden(row, should_hide)