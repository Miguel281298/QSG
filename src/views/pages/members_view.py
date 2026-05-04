from PyQt6.QtWidgets import (QWidget, QLineEdit, QPushButton, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QComboBox, QSpinBox)
from PyQt6.QtGui import QIntValidator

from utils.builders import *

class Members(QWidget):
    def __init__(self):
        super().__init__()  
        self.member_config = {
            "name": {"label": "Nombre", "widget": QLineEdit, "placeholder": "Ingrese el nombre"},
            "lastname": {"label": "Apellido", "widget": QLineEdit, "placeholder": "Ingrese el apellido"},
            "service": {"widget": QComboBox},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_register": {"text": "Registrar Miembro", "widget": QPushButton}
        }
        self.search_config = {
            "member_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese matrícula"},
            "btn_search": {"text": "Buscar", "widget": QPushButton}
        }

        self.member_fields = {}
        self.search_fields = {}
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(20)
        main_layout.addStretch()
        
        logo = create_image(350, 130, "resource/logo.png")
        
        main_layout.addWidget(logo)
        
        panels_layout = QHBoxLayout()

        panels_layout.addWidget(create_section("Registro de Miembro",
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
        self.members_table.item(row_index, 1).setText(data.name)
        self.members_table.item(row_index, 2).setText(data.lastname)
        self.members_table.item(row_index, 3).setText(data.service)
        self.members_table.item(row_index, 4).setText(data.date_end)
        self.members_table.item(row_index, 5).setText(str(data.expiration))
        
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