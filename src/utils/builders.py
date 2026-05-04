from PyQt6.QtWidgets import (QFrame, QVBoxLayout, QHBoxLayout, QGridLayout, 
                             QPushButton, QComboBox, QListView, QLineEdit, QSpinBox, 
                             QTableWidget, QHeaderView, QTableWidgetItem,
                             )
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

from .components import *
from .effects import *

def create_section(title_section, frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(gold_shadow())

    layout = QVBoxLayout()

    title = create_label(title_section, "title-label")
    title.setAlignment(Qt.AlignmentFlag.AlignCenter)

    grid = QGridLayout()
    button = None
    
    row = 0
    for key, field in config.items():        
        if field["widget"] == QPushButton:
            widget = create_button(field["text"], "btn-register", field.get("enabled", True))
            button = widget
        elif field["widget"] == QComboBox:
            widget = create_comobobox("form-input")
            grid.addWidget(widget, row, 0, 1, 2)
            widget.setView(QListView())
            row += 1
        else:
            label = create_label(field["label"], "form-label")
            if field["widget"] == QLineEdit:
                widget = create_line_edit(field["placeholder"], "form-input", field.get("readonly", False))
                if field.get("validator"):
                    widget.setValidator(field["validator"])
            elif field["widget"] == QSpinBox:
                widget = create_spinbox("form-input")
                widget.setRange(0, 0)
            
            grid.addWidget(label, row, 0)
            grid.addWidget(widget, row, 1)
            row += 1
        fields[key] = widget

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
        if field["widget"] == QPushButton:
            widget = create_button(field["text"], "btn-search")
        elif field["widget"] == QLineEdit:
            label = create_label(field["label"], "form-label")
            widget = create_line_edit(field["placeholder"], "form-input")
            if field.get("validator"):
                widget.setValidator(field["validator"])
            layout.addWidget(label) 
            
        fields[key] = widget
        layout.addWidget(widget)

    frame.setLayout(layout)
    return frame

def create_table(headers, height=321, resize_mode=QHeaderView.ResizeMode.Stretch):
    table = QTableWidget()
    table.setColumnCount(len(headers))
    
    table.setHorizontalHeaderLabels(headers)

    table.horizontalHeader().setSectionResizeMode(resize_mode)

    table.verticalHeader().setVisible(False)

    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

    table.setAlternatingRowColors(True)

    table.verticalHeader().setDefaultSectionSize(32)
    table.setFixedHeight(height)
    table.setIconSize(QSize(32, 32))

    table.setGraphicsEffect(gold_shadow())

    return table

def insert_icon_to_table(icon):
    icon_size = QSize(32, 32)
    btn_edit = QPushButton()
    btn_edit.setIcon(icon)
    btn_edit.setIconSize(icon_size)
    btn_edit.setCursor(Qt.CursorShape.PointingHandCursor)
    btn_edit.setStyleSheet("QPushButton { border: none; background-color: transparent; } ")
    return btn_edit

def fill_table(table, data_list, icon=None, callback=None):
    table.setRowCount(0)
    table.setUpdatesEnabled(False)
    table.setStyleSheet("QTableWidget::item { padding: 0px; }")
    
    last_col = table.columnCount()
    for row_idx, row_data in enumerate(data_list):
        table.insertRow(row_idx)
        
        for col_idx, value in enumerate(row_data):
            item = QTableWidgetItem(str(value))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            table.setItem(row_idx, col_idx, item)
        
        if icon and callback:
            btn_edit = insert_icon_to_table(icon)
            btn_edit.clicked.connect(lambda checked, r=row_idx: callback(r))
            
            last_col = len(row_data)
            table.setCellWidget(row_idx, last_col, btn_edit)
            
    table.setUpdatesEnabled(True)
    
def add_row_to_table(table, row_data, row_idx, icon=None, callback=None):        
    table.insertRow(row_idx)
    last_col = table.columnCount()
    for col_idx, value in enumerate(row_data):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        table.setItem(row_idx, col_idx, item)
            
        if icon and callback:
            btn_edit = insert_icon_to_table(icon)
            btn_edit.clicked.connect(lambda checked, r=row_idx: callback(r))
            
            last_col = len(row_data)
            table.setCellWidget(row_idx, last_col, btn_edit)
    
    if row_idx:
        table.scrollToBottom()
    else:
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