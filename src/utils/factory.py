from PyQt6.QtWidgets import (QFrame, QGraphicsDropShadowEffect, QVBoxLayout, QHBoxLayout,
                             QGridLayout, QLabel, QPushButton, QComboBox, QListView,
                             QLineEdit, QSpinBox, QTableWidget, QHeaderView,QTableWidgetItem,
                             QToolButton
                             )
from PyQt6.QtGui import QIcon, QColor, QIntValidator, QPixmap
from PyQt6.QtCore import QSize,Qt

def create_label(text, class_name):
    label = QLabel(text)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    label.setProperty("class", class_name)
    return label

def create_button(text, class_name):
    btn = QPushButton()
    btn.setText(text)
    btn.setProperty("class", class_name)
    return btn

def create_line_edit(placeholder, class_name):
    line_edit = QLineEdit()
    line_edit.setPlaceholderText(placeholder)
    line_edit.setProperty("class", class_name)
    return line_edit

def create_nav_btn(text, icon_path):
    btn = QToolButton()
    btn.setText(text)
    btn.setIcon(QIcon(icon_path))
    btn.setIconSize(QSize(100, 100))
    btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
    btn.setProperty("class", "btn-option")
    return btn

def shadow(radius=50, x_offset=0, y_offset=0, color=None):
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(radius)
    shadow.setXOffset(x_offset)
    shadow.setYOffset(y_offset)
    if color:
        shadow.setColor(QColor(color))
    else:
        shadow.setColor(QColor(0, 0, 0, 150))
    return shadow

def create_section(title_section, frame_name, config, fields):
    frame = QFrame()
    frame.setObjectName(frame_name)
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(shadow(color="#d4b85a"))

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

    table.setGraphicsEffect(shadow(color="#d4b85a"))

    row = table.rowCount()
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Proteína"))
    table.setItem(row, 1, QTableWidgetItem("2"))
    table.setItem(row, 2, QTableWidgetItem("$350"))
    table.setItem(row, 3, QTableWidgetItem("$700"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Agua Ciel 600 ml"))
    table.setItem(row, 1, QTableWidgetItem("1"))
    table.setItem(row, 2, QTableWidgetItem("$20"))
    table.setItem(row, 3, QTableWidgetItem("$20"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("General"))
    table.setItem(row, 1, QTableWidgetItem("1"))
    table.setItem(row, 2, QTableWidgetItem("$350"))
    table.setItem(row, 3, QTableWidgetItem("$350"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Visita"))
    table.setItem(row, 1, QTableWidgetItem("2"))
    table.setItem(row, 2, QTableWidgetItem("$40"))
    table.setItem(row, 3, QTableWidgetItem("$80"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Estudiante"))
    table.setItem(row, 1, QTableWidgetItem("1"))
    table.setItem(row, 2, QTableWidgetItem("$300"))
    table.setItem(row, 3, QTableWidgetItem("$300"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Patre Quetzal"))
    table.setItem(row, 1, QTableWidgetItem("1"))
    table.setItem(row, 2, QTableWidgetItem("$250"))
    table.setItem(row, 3, QTableWidgetItem("$250"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Quetzal"))
    table.setItem(row, 1, QTableWidgetItem("1"))
    table.setItem(row, 2, QTableWidgetItem("$250"))
    table.setItem(row, 3, QTableWidgetItem("$250"))
    
    row = row + 1
    table.insertRow(row)

    table.setItem(row, 0, QTableWidgetItem("Creatina"))
    table.setItem(row, 1, QTableWidgetItem("2"))
    table.setItem(row, 2, QTableWidgetItem("$400"))
    table.setItem(row, 3, QTableWidgetItem("$800"))

    return table

def create_footer(self):
    frame = QFrame()
    frame.setObjectName("footer")
    frame.setFrameShape(QFrame.Shape.StyledPanel)

    frame.setGraphicsEffect(shadow())

    grid = QGridLayout()
    
    image = QPixmap("resource/icons.png")
    
    icons_left = QLabel()
    icons_left.setPixmap(image.scaled(300, 75, Qt.AspectRatioMode.KeepAspectRatio, 
                                        Qt.TransformationMode.SmoothTransformation))
    icons_right = QLabel()
    icons_right.setPixmap(image.scaled(300, 75, Qt.AspectRatioMode.KeepAspectRatio, 
                                        Qt.TransformationMode.SmoothTransformation))

    self.label_total = create_label("Total: $10000.00", "form-label total")
    
    grid.addWidget(icons_left, 0, 0)
    grid.addWidget(self.label_total, 0, 1, Qt.AlignmentFlag.AlignCenter)
    grid.addWidget(icons_right, 0, 2)
    
    frame.setLayout(grid)
    return frame