from PyQt6.QtWidgets import (QApplication, QLabel, QWidget, QLineEdit, QPushButton,
                              QMessageBox, QVBoxLayout, QHBoxLayout, QGridLayout,
                              QFrame ,QComboBox, QTableWidget, QTableWidgetItem, 
                              QHeaderView, QSpinBox, QGraphicsDropShadowEffect, QListView)
from PyQt6.QtGui import QColor, QPixmap, QIntValidator
from PyQt6.QtCore import Qt
import sys

class Sales(QWidget):
    def __init__(self):
        super().__init__()
        with open("src/views/styles.qss", "r") as file:
            self.setStyleSheet(file.read())

        self.membership_config = {
            "user_id": {"label": "Matricula", "widget": QLineEdit, "placeholder": "Ingrese matrícula", "validator": QIntValidator(0, 9999)},
            "name": {"label": "Nombre", "widget": QLineEdit, "readonly": True, "placeholder": "Nombre"},
            "lastname": {"label": "Apellido", "widget": QLineEdit, "readonly": True, "placeholder": "Apellido"},
            "service": {"label": "Servicio", "widget": QLineEdit, "readonly": True, "placeholder": "Tipo de Servicio"},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_pay": {"text": "Registrar Pago", "widget": QPushButton, "enabled": False}
        }
        self.product_config = {
            "product": {"widget": QComboBox},
            "price": {"label": "Precio", "widget": QLineEdit, "readonly": True, "placeholder": "$ 0.00"},
            "stock": {"label": "Stock", "widget": QLineEdit, "readonly": True, "placeholder": "0"},
            "quantity": {"label": "Piezas", "widget": QSpinBox},
            "total": {"label": "Total", "widget": QLineEdit, "readonly": True, "placeholder": "$"},
            "btn_sale": {"text": "Registrar Venta", "widget": QPushButton, "enabled": False}
        }

        self.membership_fields = {}
        self.product_fields = {} 

        self.initialize_ui()
        self.show()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(20)
        main_layout.addStretch()
        
        label_logo = QLabel()
        logo = QPixmap("resource/logo.png")
        label_logo.setPixmap(logo.scaled(350, 130, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))
        label_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        main_layout.addWidget(label_logo)
        
        panels_layout = QHBoxLayout()
        panels_layout.setSpacing(50)

        panels_layout.addWidget(self.create_section("Membresías",
                                                    "membership-frame",
                                                    self.membership_config,
                                                    self.membership_fields))
        panels_layout.addWidget(self.create_section("Productos",
                                                    "products-frame",
                                                    self.product_config,
                                                    self.product_fields))

        main_layout.addLayout(panels_layout)

        table_section = QVBoxLayout()

        table_title = QLabel("Ventas Diarias")
        table_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        table_title.setProperty("class", "title-label")

        table_section.addWidget(table_title)
        table_section.addWidget(self.create_sales_table())

        main_layout.addLayout(table_section)
        
        layout_footer = QHBoxLayout()
        layout_footer.addWidget(self.create_footer())
        main_layout.addLayout(layout_footer)
        
        self.setup_connections()

        self.setLayout(main_layout)
        
    def setup_connections(self):
        self.membership_fields["user_id"].returnPressed.connect(self.search_member)
        self.membership_fields["user_id"].textEdited.connect(self.clean_membership_fields)
        self.membership_fields["btn_pay"].clicked.connect(self.register_membership_payment)
        
        self.product_fields["product"].currentTextChanged.connect(self.search_product)
        self.product_fields["quantity"].valueChanged.connect(self.update_total)
        self.product_fields["btn_sale"].clicked.connect(self.register_products_payment)

    def create_section(self, title_section, frame_name, config, fields):
        frame = QFrame()
        frame.setObjectName(frame_name)
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(50)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor("#d4b85a"))

        frame.setGraphicsEffect(shadow)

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
                label = QLabel(field["label"])
                label.setProperty("class", "form-label")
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

    def create_sales_table(self):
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
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(100)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor("#d4b85a"))

        table.setGraphicsEffect(shadow)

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
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor(0, 0, 0, 150))

        frame.setGraphicsEffect(shadow)

        grid = QGridLayout()
        
        icons_left = QLabel()
        image = QPixmap("resource/icons.png")
        icons_left.setPixmap(image.scaled(300, 75, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))
        
        icons_right = QLabel()
        icons_right.setPixmap(image.scaled(300, 75, Qt.AspectRatioMode.KeepAspectRatio, 
                                         Qt.TransformationMode.SmoothTransformation))

        self.label_total = QLabel("Total: $10000.00")
        self.label_total.setProperty("class", "form-label total")
        
        grid.addWidget(icons_left, 0, 0)
        grid.addWidget(self.label_total, 0, 1, Qt.AlignmentFlag.AlignCenter)
        grid.addWidget(icons_right, 0, 2)
        
        frame.setLayout(grid)
        return frame

    def search_member(self):
        ''' Aquí va consulta para obtener datos del usuario. Por el se muestran 2 ejemplos'''
        if self.membership_fields["user_id"].text() == "1234":
            self.membership_fields["name"].setText("Juan")
            self.membership_fields["lastname"].setText("Pérez")
            self.membership_fields["service"].setText("General")
            self.membership_fields["total"].setText("$ 1200.00")
            self.membership_fields["btn_pay"].setEnabled(True)
        
        if self.membership_fields["user_id"].text() == "12":
            self.membership_fields["name"].setText("Manuel")
            self.membership_fields["lastname"].setText("Lopez")
            self.membership_fields["service"].setText("Estudiante")
            self.membership_fields["total"].setText("$ 2500.00")
            self.membership_fields["btn_pay"].setEnabled(True)

    def search_product(self):
        ''' Este IF es de Test para probar el llenado del producto 1
            Solo debe que aplicarse para el index 0'''
        if self.product_fields["product"].currentIndex() != 1:
            self.clean_product_fields()
            
        if self.product_fields["product"].currentText() == "Producto 1":
            ''' Aquí va consulta para obtener precio y stock del producto 
                Por el se muestra un ejemplo'''
            self.product_fields["price"].setText("$ 100.00")
            self.product_fields["stock"].setText("10")
            self.product_fields["quantity"].setReadOnly(False)
            self.product_fields["quantity"].setRange(1, int(self.product_fields["stock"].text()))
            self.product_fields["quantity"].setValue(1)
            self.product_fields["total"].setText(f"{self.product_fields['price'].text()}")
            self.product_fields["btn_sale"].setEnabled(True)
        
    def update_total(self):
        if self.product_fields["quantity"].value() != 0:
            precio = float(self.product_fields["price"].text().replace("$", "").strip())
            cantidad = int(self.product_fields["quantity"].value())
            total = precio * cantidad
            self.product_fields["total"].setText(f"$ {total:.2f}")
    
    def clean_membership_fields(self):
        for field in self.membership_fields.values():
            if isinstance(field, QPushButton):
                field.setEnabled(False)
            elif field.isReadOnly():
                field.setText("")
            
    
    def clean_product_fields(self):
        for field in self.product_fields.values():
            if isinstance(field, QLineEdit):
                field.setText("")
            elif isinstance(field, QSpinBox):
                field.setRange(0, 0)
            elif isinstance(field, QPushButton):
                field.setEnabled(False)
        
    def register_membership_payment(self):
        try:
            ''' Aquí va consulta para guardar el pago en la base de datos '''
            QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
            self.membership_fields["user_id"].setText("")
            self.clean_membership_fields()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")

    def register_products_payment(self):
        try:
            ''' Aquí va consulta para guardar el pago en la base de datos '''
            QMessageBox.information(self, "Pago correcto", "Se ha registrado el pago")
            self.product_fields["product"].setCurrentIndex(0)
            self.clean_product_fields()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo registrar el pago: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventas = Sales()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion
