from PyQt6.QtWidgets import (QHeaderView, QMessageBox, QWidget, QVBoxLayout, QDateEdit, QComboBox, QPushButton, QLabel)
from PyQt6.QtCore import QDate, Qt

from utils.components import create_label
from utils.builders import create_image, create_panels, create_table
from utils.effects import *

class SalesHistory(QWidget):
    def __init__(self):
        super().__init__()
        today = QDate.currentDate()
        self.filter_config = {
            "date_start": {"label": "Desde", "widget": QDateEdit, "year": today.year(), "month": today.month(), "day": 1},
            "date_end": {"label": "Hasta", "widget": QDateEdit, "year": today.year(), "month": today.month(), "day": today.daysInMonth()},
            "type": {"label": "Tipo de venta", "widget": QComboBox},
            "btn_filter": {"text": "Filtrar", "widget": QPushButton, "class": "btn-filter"},
        }
        self.footer_config = {
            "total": {"label": "Total ventas", "widget": QLabel, "text": "$0.00", "class": "total-sales", "Spacing": 0, "Alignment": Qt.AlignmentFlag.AlignCenter},
            "memberships": {"label": "Membresías", "widget": QLabel, "text": "$0.00", "class": "total-sales", "Spacing": 0, "Alignment": Qt.AlignmentFlag.AlignCenter},
            "products": {"label": "Productos", "widget": QLabel,  "text": "$0.00", "class": "total-sales", "Spacing": 0, "Alignment": Qt.AlignmentFlag.AlignCenter},
            "btn_export": {"text": "Exportar Excel", "widget": QPushButton, "class": "btn-export"},
            "btn_graph": {"text": "Ver Gráfica", "widget": QPushButton, "class": "btn-graph"},
        }

        self.filter_fields = {}
        self.footer_fields = {} 
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 10, 50, 15)
        main_layout.setSpacing(20)
        
        logo = create_image(350, 130, "resource/logo.png")
        main_layout.addWidget(logo)
        
        title = create_label("Historial de Ventas", "title-label")
        main_layout.addWidget(title)
        
        panels_layout = create_panels(gold_shadow(), "filter-frame", self.filter_config, self.filter_fields)
        main_layout.addWidget(panels_layout)

        self.history_table = create_table(["Fecha", "Hora", "Concepto", "Cantidad", "Precio", "Total"], 436)
        header = self.history_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        main_layout.addWidget(self.history_table)
        
        footer = create_panels(black_shadow(), "footer", self.footer_config, self.footer_fields)
        main_layout.addWidget(footer)
        
        main_layout.addStretch()
        
        self.setLayout(main_layout)
    
    def update_totals(self, total, total_memberships, total_products):
        self.footer_fields["total"].setText(f"${total:.2f}")
        self.footer_fields["memberships"].setText(f"${total_memberships:.2f}")
        self.footer_fields["products"].setText(f"${total_products:.2f}")
    
    def show_message(self, title, message, type_="info"):
        if type_ == "info":
            QMessageBox.information(self, title, message)
        else:
            QMessageBox.warning(self, title, message)