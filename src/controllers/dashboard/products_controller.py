from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import Qt

from services.products_service import ProductsService
from utils.builders import fill_table, add_row_to_table

class ProductsController:
    def __init__(self, view, on_product_callback=None):
        self.view = view
        self.service = ProductsService()
        self.on_product_callback = on_product_callback
        self.editable = False
        self.id = None
        self.edit_icon = QIcon("resource/edit.png")
        self.hide_icon = QIcon("resource/hide.png")
        self.show_icon = QIcon("resource/show.png")

        self.setup_connections()
        self.load_products()
        self.load_combobox()

    def setup_connections(self):
        self.view.product_fields["btn_register"].clicked.connect(self.register_product)
        self.view.product_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.search_fields["product_name"].returnPressed.connect(self.search_product)
        self.view.search_fields["btn_search"].clicked.connect(self.search_product)
        self.view.search_fields["show_inactive"].clicked.connect(self.search_product)
        
    def load_combobox(self):
        combo = self.view.product_fields["type"]
        combo.addItem("----- Seleccionar el tipo -----")
        combo.addItem("Producto")
        combo.addItem("Servicio")

    def load_products(self):
        products_data = self.service.get_all_products()
        data = []
        row_colors = []
        status_icons = {
            1: self.hide_icon,
            0: self.show_icon
        }
        for p in products_data:
            data.append([p.id, "Producto", p.name, f"${p.price:.2f}", f"{p.stock} unidades", p.is_active])
            if p.stock > 0:
                row_colors.append(None)
            else:
                row_colors.append(QColor(200, 50, 50))
        
        actions = [(self.edit_icon, self.handle_edit), (status_icons, self.handle_hide)]
        
        fill_table(self.view.products_table, data, actions, row_colors, has_hidden=True)
        self.search_product()

    def handle_edit(self, row_index):
        table = self.view.products_table
        
        table.selectRow(row_index)

        self.id = table.item(row_index, 0).text()
        product_name = table.item(row_index, 2).text()
        product_price = table.item(row_index, 3).text().replace("$", "").strip()
        product_stock = table.item(row_index, 4).text().split()[0]

        self.view.product_fields["name"].setText(product_name)
        self.view.product_fields["price"].setText(product_price)
        self.view.product_fields["stock"].setText(product_stock)

        self.editable = True
    
    def handle_hide(self, row_index):
        item = self.view.products_table.item(row_index, 0)
        if item:
            product = item.data(Qt.ItemDataRole.UserRole)
            if product["id"] == 1:
                self.view.show_message("Información", "Este producto no puede ser ocultado")
            elif product["id"] > 1:
                new_status = 0 if product["status"] == 1 else 1
                success = self.service.update_product_status(product["id"], new_status)
                
                if success:
                    msg = "Producto Ocultado" if new_status == 0 else "Producto Activado"
                    self.view.show_message("Información", msg)
                    self.load_products()
                    if self.on_product_callback:
                        self.on_product_callback()
            else:
                self.view.show_message("Error", "Producto no encontrado")
        else:
            self.view.show_message("Error", "No se puedo ocultar el producto", "error")

    def edit_product(self, product):
        selected_items = self.view.products_table.selectedItems()
        if not selected_items:
            return
            
        row_index = selected_items[0].row()
        product_id = self.view.products_table.item(row_index, 0).text()

        action = self.view.confirm_edition()
        
        if action == "edit":
            updated_product = self.service.register_product(product, product_id, self.editable)
            self.view.update_row_data(row_index, updated_product)
            self.view.show_message("Éxito", "Producto Actualizado")
            if self.on_product_callback:
                self.on_product_callback()
            self.editable = False
            self.id = None
            self.view.clean_product_fields()

    def register_product(self):
        try:
            name = self.view.product_fields["name"].text().strip()
            kind = self.view.product_fields["type"].currentText() if self.view.product_fields["type"].currentIndex() != 0 else None
            price = self.view.product_fields["price"].text().strip()
            stock = self.view.product_fields["stock"].text().strip()

            if not name:
                self.view.show_message("Datos Faltantes", "Nombre vacío")
                return
            
            if not kind:
                self.view.show_message("Datos Faltantes", "No se ha seleccionado un tipo")
                return

            if not price:
                self.view.show_message("Datos Faltantes", "Precio vacío")
                return
            
            if not stock:
                self.view.show_message("Datos Faltantes", "Stock vacío")
                return
            
            product = {"name": name, "type": kind, "price": price, "stock": stock}
            if not self.editable:
                product_id = self.service.register_product(product)
                self.view.show_message("Éxito", "Producto Registrado")
                new_product = self.service.get_last_product(product_id)
                self.refresh_products_display(new_product)
                if self.on_product_callback:
                    self.on_product_callback()
                self.view.clean_product_fields()
            else:
                self.edit_product(product)
        
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except:
            self.view.show_message("Error", "Problemas con la conexión", "error")
    
    def refresh_products_display(self, last_product):
        row_color = QColor(200, 50, 50) if last_product.stock == 0 else None
        add_row_to_table(self.view.products_table, 
                         [last_product.id, 
                          "Producto",
                          last_product.name, 
                          f"${last_product.price:.2f}", 
                          f"{last_product.stock} unidades",
                          last_product.is_active],
                         self.view.products_table.rowCount(),
                         [(self.edit_icon, self.handle_edit), (self.hide_icon, self.handle_hide)],
                         row_color,
                         True)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.change_service = None
        self.view.clean_product_fields()
        
    def search_product(self):
        product_name = self.view.search_fields["product_name"].text()
        show_all = self.view.search_fields["show_inactive"].isChecked()
        self.view.search_product(product_name, show_all)