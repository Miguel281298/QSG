from PyQt6.QtWidgets import QLabel, QPushButton, QLineEdit, QToolButton, QComboBox, QSpinBox, QListView
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtCore import QSize, Qt

from .effects import *

def create_image(width, height, path):
    label = QLabel()
    logo = QPixmap(path)
    label.setPixmap(logo.scaled(width, height, Qt.AspectRatioMode.KeepAspectRatio, 
                                 Qt.TransformationMode.SmoothTransformation))
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return label

def create_label(text="", class_name=""):
    label = QLabel(text)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    label.setProperty("class", class_name)
    return label

def create_button(text, class_name, enabled=True):
    btn = QPushButton(text)
    btn.setProperty("class", class_name)
    btn.setEnabled(enabled)
    return btn

def create_line_edit(placeholder, class_name, readonly=False):
    line_edit = QLineEdit()
    line_edit.setPlaceholderText(placeholder)
    line_edit.setProperty("class", class_name)
    line_edit.setReadOnly(readonly)
    return line_edit

def create_comobobox(class_name):
    combobox = QComboBox()
    combobox.setProperty("class", class_name)
    combobox.setView(QListView())
    combobox.setMaxVisibleItems(8)
    return combobox

def create_spinbox(class_name):
    spinbox = QSpinBox()
    spinbox.setProperty("class", class_name)
    return spinbox

def create_nav_btn(text, icon_path, layout=None, button_group=None, checkable=True):
    btn = QToolButton()
    btn.setText(text)
    btn.setIcon(QIcon(icon_path))
    btn.setIconSize(QSize(100, 100))
    btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
    btn.setProperty("class", "btn-option")

    if checkable:
        btn.setCheckable(True)

    if layout is not None:
        layout.addWidget(btn)

    if button_group is not None:
        button_group.addButton(btn)

    return btn