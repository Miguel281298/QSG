from PyQt6.QtWidgets import (QFrame, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QComboBox, 
                             QListView, QLineEdit, QSpinBox, QTableWidget, QHeaderView, QTableWidgetItem,
                             QStyledItemDelegate, QStyle)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QBrush

from .components import *
from .effects import *


class NoHoverDelegate(QStyledItemDelegate):
    def initStyleOption(self, option, index):
        super().initStyleOption(option, index)
        option.state &= ~QStyle.StateFlag.State_MouseOver


def create_section(title, frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(gold_shadow())

    layout = QVBoxLayout()

    if not isinstance(title, QLabel):
        title = create_label(title, "title-label")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(title)

    grid = QGridLayout()
    layout_buttons = QHBoxLayout()
    layout_buttons.setContentsMargins(0, 0, 0, 0)
    layout_buttons.setAlignment(Qt.AlignmentFlag.AlignCenter)
    button = None
    
    row = 0
    for key, field in config.items():        
        if field["widget"] == QPushButton:
            widget = create_button(field["text"], field.get("class", "btn-register"), field.get("enabled", True))
            layout_buttons.addWidget(widget)
            button = widget
        elif field["widget"] == QComboBox:
            widget = create_combobox("register", field.get("editable", False))
            grid.addWidget(widget, row, 0, 1, 2)
            widget.setView(QListView())
            row += 1
        elif field["widget"] == QLabel:
            widget = create_label(field["label"], field.get("class", "form-label"))
            grid.addWidget(widget, row, 0, 1, 2)
            row += 1
        else:
            label = create_label(field["label"], "form-label")
            if field.get("type", False):
                fields["label"] = label
            if field["widget"] == QLineEdit:
                widget = create_line_edit(field["placeholder"], "register", field.get("readonly", False))
                if field.get("validator"):
                    widget.setValidator(field["validator"])
            elif field["widget"] == QSpinBox:
                widget = create_spinbox("register")
                widget.setRange(0, 0)
            elif field["widget"] == QDateEdit:
                widget = create_date_edit(field["year"], field["month"], field["day"])
            
            grid.addWidget(label, row, 0)
            grid.addWidget(widget, row, 1)
            row += 1
        fields[key] = widget

    layout.addLayout(grid)
    if button:
        layout.addLayout(layout_buttons)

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
            widget = create_line_edit(field["placeholder"], "register")
            if field.get("validator"):
                widget.setValidator(field["validator"])
            layout.addWidget(label) 
        else:
            widget = create_checkbox(field["label"], "checkbox-label inactive")
            
        fields[key] = widget
        layout.addWidget(widget)

    frame.setLayout(layout)
    return frame

def create_panels(shadow, frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(shadow)
    
    layout = QHBoxLayout()
    layout_buttons = QHBoxLayout()
    layout_buttons.setContentsMargins(25, 0, 0, 0)
    layout_buttons.setSpacing(10)
    buttons = False
    
    for key, field in config.items():
        if key == "icons":
            icons = create_image(field["width"], field["height"], field["path"])
            layout.addWidget(icons)
            continue
        if field["widget"] == QPushButton:
            widget = create_button(field["text"], field.get("class", ''))
            layout_buttons.addWidget(widget)
            buttons = True
        else:
            columna_layout = QVBoxLayout()
            if "Spacing" in field:
                columna_layout.setSpacing(field["Spacing"])
            if field.get("Alignment"):
                columna_layout.setAlignment(field["Alignment"])
            
            label = create_label(field["label"], "form-label")
            columna_layout.addWidget(label)
            if field["widget"] == QDateEdit:
                widget = create_date_edit(field["year"], field["month"], field["day"])
            elif field["widget"] == QComboBox:
                widget = create_combobox("register")
            else:
                widget = create_label(field["text"], field["class"])
                
            columna_layout.addWidget(widget)
            layout.addLayout(columna_layout)
            
        fields[key] = widget
    
    if buttons:
        layout.addLayout(layout_buttons)

    frame.setLayout(layout)
    return frame

def create_table(headers, height=300, resize_mode=QHeaderView.ResizeMode.Stretch):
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
    table.setItemDelegate(NoHoverDelegate(table))

    return table

def insert_icon_to_table(icon):
    icon_size = QSize(32, 32)
    btn_edit = QPushButton()
    btn_edit.setIcon(icon)
    btn_edit.setIconSize(icon_size)
    btn_edit.setCursor(Qt.CursorShape.PointingHandCursor)
    btn_edit.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    btn_edit.setStyleSheet("border: none; background-color: transparent; ")
    return btn_edit

def fill_table(table, data_list, actions=None, row_colors=None, hidden_keys=None):
    table.setRowCount(0)
    actions = actions or []
    row_colors = row_colors or []

    for row_idx, row_data in enumerate(data_list):
        table.insertRow(row_idx)
        
        if hidden_keys:
            hidden_data = {}
            for i, key in enumerate(hidden_keys):
                hidden_data[key] = row_data[i]
            visible_data = row_data[len(hidden_data):]
        else:
            visible_data = row_data

        row_color = row_colors[row_idx] if row_idx < len(row_colors) and row_colors[row_idx] else QBrush()
        font_color = QColor(255, 255, 255) if row_color == QBrush(QColor(200, 50, 50)) else QBrush()
        
        for col_idx, value in enumerate(visible_data):
            item = QTableWidgetItem(str(value))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter) 
            item.setBackground(row_color)
            item.setForeground(font_color)
            
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsSelectable)
            
            table.setItem(row_idx, col_idx, item)
            
            if col_idx == 0 and hidden_keys:
                item.setData(Qt.ItemDataRole.UserRole, hidden_data)
        
        start_action_col = len(visible_data)
        for act_idx, (icon, callback) in enumerate(actions):
            current_col = start_action_col + act_idx
            
            icon_cell_item = QTableWidgetItem("")
            icon_cell_item.setBackground(row_color)
            table.setItem(row_idx, current_col, icon_cell_item)
            
            if isinstance(icon, dict):
                icon = icon[hidden_data["status"]]
            
            btn = insert_icon_to_table(icon)
            btn.clicked.connect(lambda checked, r=row_idx, cb=callback: cb(r))
            table.setCellWidget(row_idx, current_col, btn)
    table.viewport().update()


def add_row_to_table(table, row_data, row_idx, actions=None, row_color=None, hidden_keys=None):
    table.insertRow(row_idx)
    actions = actions or []
    
    if hidden_keys:
        hidden_data = {}
        for i, key in enumerate(hidden_keys):
            hidden_data[key] = row_data[i]
        visible_data = row_data[len(hidden_data):]
    else:
        visible_data = row_data
        
    row_color = row_color or QBrush()
    font_color = QColor(255, 255, 255) if row_color == QBrush(QColor(200, 50, 50)) else QBrush()
    
    for col_idx, value in enumerate(visible_data):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        item.setBackground(row_color)
        item.setForeground(font_color)
        table.setItem(row_idx, col_idx, item)
        
        if col_idx == 0 and hidden_keys:
            item.setData(Qt.ItemDataRole.UserRole, hidden_data)
            
    start_action_col = len(visible_data)
    for act_idx, (icon, callback) in enumerate(actions):
        current_col = start_action_col + act_idx
        
        icon_cell_item = QTableWidgetItem("")
        icon_cell_item.setBackground(row_color)
        table.setItem(row_idx, current_col, icon_cell_item)
        
        if isinstance(icon, dict):
            icon = icon[hidden_data["status"]]
        
        btn = insert_icon_to_table(icon)
        btn.clicked.connect(lambda checked, r=row_idx, cb=callback: cb(r))
        table.setCellWidget(row_idx, current_col, btn)
    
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
    
    icons_left = create_image(300, 75, "icons.png")
    icons_right = create_image(300, 75, "icons.png")
    
    grid.addWidget(icons_left, 0, 0)
    grid.addWidget(total_label, 0, 1, Qt.AlignmentFlag.AlignCenter)
    grid.addWidget(icons_right, 0, 2)
    
    frame.setLayout(grid)
    return frame
