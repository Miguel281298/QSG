from PyQt6.QtWidgets import (QFrame, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, 
                             QPushButton, QComboBox, QListView, QLineEdit, QSpinBox, 
                             QTableWidget, QHeaderView,QTableWidgetItem,
                             )
from PyQt6.QtCore import Qt

from .components import *
from .effects import *

def create_section(title_section, frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(gold_shadow())

    layout = QVBoxLayout()

    title = QLabel(title_section)
    title.setAlignment(Qt.AlignmentFlag.AlignCenter)
    title.setProperty("class", "title-label")

    grid = QGridLayout()
    button = None
    
    row = 0
    for key, field in config.items():
        widget = field["widget"]()
        widget.setProperty("class", "form-input")
        fields[key] = widget
        
        if isinstance(widget, QPushButton):
            widget.setText(field["text"])
            widget.setEnabled(field["enabled"])
            widget.setProperty("class", "btn-register")
            button = widget
        
        elif isinstance(widget, QComboBox):
            grid.addWidget(widget, row, 0, 1, 2)
            widget.addItems(["----- Seleccionar producto -----", "Producto 1", "Producto 2","Producto 3"])
            widget.setView(QListView())
            row += 1
        else:
            label = create_label(field["label"], "form-label")
            if isinstance(widget, QLineEdit):
                widget.setPlaceholderText(field["placeholder"])
                widget.setReadOnly(field.get("readonly", False))
                if field.get("validator"):
                    widget.setValidator(field["validator"])
            elif isinstance(widget, QSpinBox):
                widget.setRange(0, 0)
            
            grid.addWidget(label, row, 0)
            grid.addWidget(widget, row, 1)
            row += 1

    layout.addWidget(title)
    layout.addLayout(grid)
    if button:
        layout.addWidget(button, alignment=Qt.AlignmentFlag.AlignCenter)

    frame.setLayout(layout)
    return frame

def create_sales_table():
    table = QTableWidget()
    table.setColumnCount(4)
    
    table.setHorizontalHeaderLabels(["Concepto", "Cantidad", "Precio", "Total"])

    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    table.verticalHeader().setVisible(False)

    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

    table.setAlternatingRowColors(True)

    table.verticalHeader().setDefaultSectionSize(32)
    table.setFixedHeight(225)

    table.setGraphicsEffect(gold_shadow())

    row = table.rowCount()
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Proteína"))
    table.setItem(row, 1, QTableWidgetItem("2"))
    table.setItem(row, 2, QTableWidgetItem("$350"))
    table.setItem(row, 3, QTableWidgetItem("$700"))

    return table

def create_footer(total_label):
    frame = QFrame()
    frame.setObjectName("footer")
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(black_shadow())

    grid = QGridLayout()
    
    icons_left = create_image(300, 75, "resource/icons.png")
    icons_right = create_image(300, 75, "resource/icons.png")
    
    grid.addWidget(icons_left, 0, 0)
    grid.addWidget(total_label, 0, 1, Qt.AlignmentFlag.AlignCenter)
    grid.addWidget(icons_right, 0, 2)
    
    frame.setLayout(grid)
    return frame