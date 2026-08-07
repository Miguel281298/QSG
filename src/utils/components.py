from PyQt6.QtWidgets import (QLabel, QPushButton, QLineEdit, QCheckBox, QToolButton, QComboBox, QSpinBox, QListView, QDateEdit)
from PyQt6.QtGui import QIcon, QPixmap, QTextCharFormat
from PyQt6.QtCore import QSize, Qt, QDate

from .effects import *
from utils.resources import resource_path

def create_image(width, height, path):
    label = QLabel()
    logo = QPixmap(str(resource_path(path)))
    label.setPixmap(logo.scaled(width, height, Qt.AspectRatioMode.KeepAspectRatio, 
                                 Qt.TransformationMode.SmoothTransformation))
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return label

def create_label(text="", class_name="", alignment=Qt.AlignmentFlag.AlignCenter):
    label = QLabel(text)
    label.setAlignment(alignment)
    label.setProperty("class", class_name)
    return label

def create_button(text, class_name, enabled=True):
    btn = QPushButton(text)
    btn.setProperty("class", class_name)
    btn.setEnabled(enabled)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    return btn

def create_line_edit(placeholder, class_name, readonly=False):
    line_edit = QLineEdit()
    line_edit.setPlaceholderText(placeholder)
    line_edit.setProperty("class", class_name)
    line_edit.setReadOnly(readonly)
    return line_edit

def create_checkbox(text, class_name):
    checkbox = QCheckBox(text)
    checkbox.setProperty("class", class_name)
    checkbox.setCursor(Qt.CursorShape.PointingHandCursor)
    return checkbox

def create_combobox(class_name, editable=False):
    combobox = QComboBox()
    combobox.setProperty("class", class_name)
    combobox.setView(QListView())
    combobox.setMaxVisibleItems(8)
    combobox.setCursor(Qt.CursorShape.PointingHandCursor)
    combobox.setEditable(editable)
    return combobox

def create_spinbox(class_name):
    spinbox = QSpinBox()
    spinbox.setProperty("class", class_name)
    return spinbox

def create_nav_btn(text, icon_path, layout=None, button_group=None, checkable=True):
    btn = QToolButton()
    btn.setText(text)
    btn.setIcon(QIcon(str(resource_path(icon_path))))
    btn.setIconSize(QSize(100, 100))
    btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
    btn.setProperty("class", "btn-option")
    btn.setCursor(Qt.CursorShape.PointingHandCursor)

    if checkable:
        btn.setCheckable(True)

    if layout is not None:
        layout.addWidget(btn)

    if button_group is not None:
        button_group.addButton(btn)

    return btn

def create_date_edit(year, month, day):
    date_edit = QDateEdit(QDate(year, month, day))
    date_edit.setCalendarPopup(True)
    date_edit.setCursor(Qt.CursorShape.PointingHandCursor)

    calendar = date_edit.calendarWidget()

    state = {"last_date": None}

    def update_selection_format(date):
        cal = date_edit.calendarWidget()
        if not cal:
            return

        if state["last_date"] is not None:
            cal.setDateTextFormat(state["last_date"], QTextCharFormat())

        fmt = QTextCharFormat()
        fmt.setBackground(QColor("#8f0011"))
        fmt.setForeground(QColor("#ffffff"))
        cal.setDateTextFormat(date, fmt)
        state["last_date"] = date

    update_selection_format(date_edit.date())
    date_edit.userDateChanged.connect(update_selection_format)

    prev_button = calendar.findChild(QToolButton, "qt_calendar_prevmonth")
    prev_button.setIcon(QIcon(str(resource_path("left_arrow.png"))))
    prev_button.setIconSize(QSize(25, 20))

    next_button = calendar.findChild(QToolButton, "qt_calendar_nextmonth")
    next_button.setIcon(QIcon(str(resource_path("right_arrow.png"))))
    next_button.setIconSize(QSize(25, 20))
    return date_edit