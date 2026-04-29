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
            widget.setEnabled(field.get("enabled", True))
            widget.setProperty("class", "btn-register")
            button = widget
        
        elif isinstance(widget, QComboBox):
            grid.addWidget(widget, row, 0, 1, 2)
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

def create_search_section(frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    layout = QHBoxLayout()
    layout.setSpacing(8)

    for key, field in config.items():
        widget = field["widget"]()
        fields[key] = widget
        
        if isinstance(widget, QPushButton):
            widget.setText(field["text"])
            widget.setProperty("class", "btn-search")
            layout.addWidget(widget)
        
        elif isinstance(widget, QLineEdit):
            label = create_label(field["label"], "form-label")
            widget.setPlaceholderText(field["placeholder"])
            widget.setProperty("class", "form-input")
            if field.get("validator"):
                widget.setValidator(field["validator"])
            layout.addWidget(label) 
            layout.addWidget(widget)

    frame.setLayout(layout)
    return frame

def create_table(headers, height=325):
    table = QTableWidget()
    table.setColumnCount(len(headers))
    
    table.setHorizontalHeaderLabels(headers)

    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    table.verticalHeader().setVisible(False)

    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

    table.setAlternatingRowColors(True)

    table.verticalHeader().setDefaultSectionSize(32)
    table.setFixedHeight(height)

    table.setGraphicsEffect(gold_shadow())

    return table

def fill_table(table, sales_list):
    table.setRowCount(0)
    for row_idx, row_data in enumerate(sales_list):
        table.insertRow(row_idx)
        for col_idx, value in enumerate(row_data):
            item = QTableWidgetItem(str(value))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            table.setItem(row_idx, col_idx, item)
            
def add_row_to_table(table, row_data):
    table.insertRow(0)
    for col_idx, value in enumerate(row_data):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        table.setItem(0, col_idx, item)
    table.scrollToTop()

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