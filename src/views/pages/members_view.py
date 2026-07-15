from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout, QComboBox)
from PyQt6.QtGui import QColor, QRegularExpressionValidator
from PyQt6.QtCore import QRegularExpression

from utils.builders import *

class Members(QWidget):
    def __init__(self):
        super().__init__()  
        self.member_config = {
            "name": {"label": "Nombre", "widget": QLineEdit, "placeholder": "Ingrese el nombre", 
                     "validator": QRegularExpressionValidator(QRegularExpression(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ]+(\s[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ]+)*$"))},
            "lastname": {"label": "Apellido", "widget": QLineEdit, "placeholder": "Ingrese el apellido", 
                         "validator": QRegularExpressionValidator(QRegularExpression(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ]+(\s[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ]+)*$"))},
            "service": {"widget": QComboBox},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_register": {"text": "Registrar", "widget": QPushButton},
            "btn_cancel": {"text": "Cancelar", "widget": QPushButton}
        }
        self.search_config = {
            "member_data": {"label": "Miembro a buscar", "widget": QLineEdit, "placeholder": "ID, Nombre o Apellido",
                            "validator": QRegularExpressionValidator(QRegularExpression(r"^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s]*$"))},
            "btn_search": {"text": "Buscar", "widget": QPushButton}
        }

        self.member_fields = {}
        self.search_fields = {}
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        main_layout.setSpacing(20)
        
        logo = create_image(350, 130, "resource/logo.png")
        main_layout.addWidget(logo)
        
        self.title = create_label("Registro de Miembro", "title-label")
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section(self.title,
                                               "member-frame",
                                               self.member_config,
                                               self.member_fields))
        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()
        table_section.setSpacing(0)

        table_title = create_label("Miembros", "title-label")
        table_section.addWidget(table_title)
        table_section.addWidget(create_search_section("search-frame", self.search_config, self.search_fields))
        
        self.members_table = create_table(
            ["ID", "Nombre(s)", "Apellidos", "Servicio", "Fecha Fin", "Vencimiento", "Editar"],
            resize_mode=QHeaderView.ResizeMode.ResizeToContents)
        header = self.members_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        table_section.addWidget(self.members_table)

        main_layout.addLayout(table_section)
        
        main_layout.addStretch()

        self.setLayout(main_layout)
        
    def show_price(self, price=None):
        self.member_fields["total"].setText(f"$ {price:.2f}")
        
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
            
    def clean_member_fields(self):
        for field in self.member_fields.values():
            if isinstance(field, QLineEdit):
                field.setText("")
            if isinstance(field, QComboBox):
                field.setCurrentIndex(0)
    
    def edition_mode(self):
        self.title.setText("Edición de Miembro")
        self.member_fields["btn_register"].setText("Editar")
        for field in self.member_fields.values():
            if not isinstance(field, QPushButton):
                field.setProperty("class", "editing")
                field.style().unpolish(field)
                field.style().polish(field)
    
    def registration_mode(self):
        self.title.setText("Registro de Miembro")
        self.member_fields["btn_register"].setText("Registrar")
        for field in self.member_fields.values():
            if not isinstance(field, QPushButton):
                field.setProperty("class", "register")
                field.style().unpolish(field)
                field.style().polish(field)
                
    def type_edition(self):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirmar Movimiento")
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setText("¿Qué deseas realizar?")
        
        btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        btn_edit = msg_box.addButton("Editar", QMessageBox.ButtonRole.ActionRole)
        btn_new_sale = msg_box.addButton("Venta", QMessageBox.ButtonRole.AcceptRole)
        
        msg_box.exec()
        
        if msg_box.clickedButton() == btn_edit:
            return "edit"
        elif msg_box.clickedButton() == btn_new_sale:
            return "new_sale"
        return "cancel"
    
    def update_row_data(self, row_index, data):
        is_expired = str(data.expiration) == "Vencido"
        row_color = QColor(200, 50, 50) if is_expired else QBrush()
        font_color = QColor(255, 255, 255) if row_color == QBrush(QColor(200, 50, 50)) else QBrush()

        values = [data.id, data.name, data.lastname, data.service, data.date_end, str(data.expiration)]
        
        for col, val in enumerate(values):
            item = self.members_table.item(row_index, col)
            if item:
                item.setText(str(val))
                item.setBackground(row_color)
                item.setForeground(font_color)
        
        column_icon = len(values)
        icon_item = self.members_table.item(row_index, column_icon)
        if icon_item:
            icon_item.setBackground(row_color)
        
    def search_member(self, text):
        search_text = text.lower()
        for row in range(self.members_table.rowCount()):
            match = False
            for column in [0, 1, 2]: 
                item = self.members_table.item(row, column)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.members_table.setRowHidden(row, not match) #  They hiden the rows that don't match the search text