from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QDateEdit, QComboBox, QPushButton, QLineEdit, QHeaderView, QMessageBox)
from PyQt6.QtCore import QDate, QRegularExpression, Qt
from PyQt6.QtGui import QRegularExpressionValidator

from utils.components import create_label
from utils.builders import create_image, create_section, create_panels, create_table
from utils.effects import *

class Expenses(QWidget):
    def __init__(self):
        super().__init__()
        today = QDate.currentDate()
        self.filter_config = {
            "date_start": {"label": "Desde", "widget": QDateEdit, "year": today.year(), "month": today.month(), "day": 1},
            "date_end": {"label": "Hasta", "widget": QDateEdit, "year": today.year(), "month": today.month(), "day": today.daysInMonth()},
            "btn_filter": {"text": "Filtrar", "widget": QPushButton, "class": "btn-filter"},
        }      
        self.expense_config = {
            "date": {"label": "Fecha", "widget": QDateEdit, "year": today.year(), "month": today.month(), "day": today.day()},
            "label": {"label": "Concepto de pago", "widget": QLabel, "type": True},
            "expenses": {"widget": QComboBox, "editable": True},
            "total": {"label": "Monto", "widget": QLineEdit, "placeholder": "Ingrese el monto", 
                      "validator": QRegularExpressionValidator(QRegularExpression(r"^[0-9]+(\.[0-9]{1,2})?$"))},
            "btn_register": {"text": "Registrar", "widget": QPushButton},
            "btn_cancel": {"text": "Cancelar", "widget": QPushButton}
        }
        self.footer_config = {
            "icons": {"width": 300, "height": 75, "path": "resource/icons.png"},
            "total": {"label": "Total de gastos", "widget": QLabel, "text": "$0.00", "class": "total-sales", "Spacing": 0, "Alignment": Qt.AlignmentFlag.AlignCenter},
            "btn_export": {"text": "Exportar Excel", "widget": QPushButton, "class": "btn-export"},
            "btn_graph": {"text": "Ver Gráfica", "widget": QPushButton, "class": "btn-graph"},
        }
        
        self.filter_fields = {}
        self.expense_fields = {}
        self.footer_fields = {}
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 10, 50, 15)
        main_layout.setSpacing(20)
        
        logo = create_image(350, 130, "resource/logo.png")
        main_layout.addWidget(logo)
        
        title = create_label("Historial de Gastos", "title-label")
        main_layout.addWidget(title)
        
        filter_layout = create_panels(gold_shadow(), "filter-frame", self.filter_config, self.filter_fields)
        main_layout.addWidget(filter_layout)
        
        panels_layout = QHBoxLayout()
        panels_layout.addWidget(create_section("Registro de Gastos", "expenses-frame", self.expense_config, self.expense_fields))

        self.history_table = create_table(["Fecha", "Concepto", "Monto", "Editar"], 436, resize_mode=QHeaderView.ResizeMode.ResizeToContents)
        header = self.history_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        panels_layout.addWidget(self.history_table)
        
        main_layout.addLayout(panels_layout)
        
        layout_footer = QHBoxLayout()
        layout_footer.addWidget(create_panels(black_shadow(), "footer", self.footer_config, self.footer_fields))
        main_layout.addLayout(layout_footer)
        
        main_layout.addStretch()
        
        self.setLayout(main_layout)
    
    def clean_expense_fields(self):
        self.expense_fields['date'].setDate(QDate.currentDate())
        self.expense_fields['expenses'].setCurrentIndex(0)
        self.expense_fields['total'].setText("")
    
    def edition_mode(self):
        self.expense_fields["btn_register"].setText("Editar")
        for field in self.expense_fields.values():
            if not isinstance(field, QPushButton) and not isinstance(field, QLabel):
                field.setProperty("class", "editing")
                field.style().unpolish(field)
                field.style().polish(field)
                
    def registration_mode(self):
        self.expense_fields["btn_register"].setText("Registrar")
        for field in self.expense_fields.values():
            if not isinstance(field, QPushButton) and not isinstance(field, QLabel):
                field.setProperty("class", "register")
                field.style().unpolish(field)
                field.style().polish(field)
    
    def update_total(self, total):
        self.footer_fields["total"].setText(f"${total:.2f}")
    
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)
    
    def confirm_action(self):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirmar Movimiento")
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setText("¿Estas seguro?")
        
        btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        btn_acept = msg_box.addButton("Si", QMessageBox.ButtonRole.ActionRole)
        
        msg_box.exec()
        
        if msg_box.clickedButton() == btn_acept:
            return True
        return False