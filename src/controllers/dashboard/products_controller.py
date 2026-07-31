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
        self.hidden_keys = ["id", "status"]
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
        combo.addItem("------- Seleccionar el tipo -------")
        combo.addItem("Producto")
        combo.addItem("Servicio")

    def load_products(self):
        try:
            products_data = self.service.get_all_products()
            data = []
            row_colors = []
            status_icons = {
                1: self.hide_icon,
                0: self.show_icon
            }
            for p in products_data:
                data.append([p.id, p.is_active, "Producto", p.name, f"${p.price:.2f}", f"{p.stock} unidades"])
                if p.stock > 0:
                    row_colors.append(None)
                else:
                    row_colors.append(QColor(200, 50, 50))
            
            actions = [(self.edit_icon, self.handle_edit), (status_icons, self.handle_hide)]
            fill_table(self.view.products_table, data, actions, row_colors, hidden_keys=self.hidden_keys)
            self.search_product()
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los productos", "error")

    def register_product(self):
        try:
            name = self.view.product_fields["name"].text().strip()
            kind = self.view.product_fields["type"].currentText() if self.view.product_fields["type"].currentIndex() != 0 else None
            price = self.view.product_fields["price"].text().strip()
            stock = self.view.product_fields["stock"].text().strip()
            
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
            
    def handle_edit(self, row_index):
        try:
            table = self.view.products_table
            table.selectRow(row_index)

            self.id = table.item(row_index, 0).data(Qt.ItemDataRole.UserRole)["id"]
            product_name = table.item(row_index, 1).text()
            product_price = table.item(row_index, 2).text().replace("$", "").strip()
            product_stock = table.item(row_index, 3).text().split()[0]

            self.view.product_fields["name"].setText(product_name)
            self.view.product_fields["price"].setText(product_price)
            self.view.product_fields["stock"].setText(product_stock)

            self.editable = True
            self.view.edition_mode()
        except Exception:
            self.view.show_message("Error", "Problemas al obtener los datos del producto", "error")
    
    def handle_hide(self, row_index):
        try:
            item = self.view.products_table.item(row_index, 0)
            if not item:
                raise ValueError("Fila vacia o no seleccionada")
            
            product = item.data(Qt.ItemDataRole.UserRole)
            if product["id"] == 1:
                self.view.show_message("Informacion", "Este producto no puede ser ocultado")
                return
            
            new_status = 0 if product["status"] == 1 else 1
            success = self.service.update_product_status(product["id"], new_status)
            
            if success:
                msg = "Producto Ocultado" if new_status == 0 else "Producto Activado"
                self.view.show_message("Informacion", msg)
                self.load_products()
                if self.on_product_callback:
                    self.on_product_callback()
        except Exception as e:
            self.view.show_message("Error", str(e), "error")

    def edit_product(self, product):
        try:
            selected_items = self.view.products_table.selectedItems()
            if not selected_items:
                return
                
            row_index = selected_items[0].row()
            product["id"] = self.id

            action = self.view.confirm_edition()
            
            if action == "edit":
                updated_product = self.service.register_product(product, self.editable)
                self.view.update_row_data(row_index, updated_product)
                self.view.show_message("Éxito", "Producto Actualizado")
                if self.on_product_callback:
                    self.on_product_callback()
                    
                self.editable = False
                self.id = None
                self.view.registration_mode()
                self.view.clean_product_fields()
                
        except ValueError as e:
            self.view.show_message("Validacion", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo editar el producto {str(e)}", "error")
    
    def refresh_products_display(self, last_product):
        row_color = QColor(200, 50, 50) if last_product.stock == 0 else None
        add_row_to_table(self.view.products_table, 
                         [last_product.id, 
                          last_product.is_active,
                          "Producto",
                          last_product.name, 
                          f"${last_product.price:.2f}", 
                          f"{last_product.stock} unidades"],
                         self.view.products_table.rowCount(),
                         [(self.edit_icon, self.handle_edit), (self.hide_icon, self.handle_hide)],
                         row_color,
                         hidden_keys=self.hidden_keys)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.view.registration_mode()
        self.view.clean_product_fields()
        
    def search_product(self):
        product_name = self.view.search_fields["product_name"].text()
        show_all = self.view.search_fields["show_inactive"].isChecked()
        self.view.search_product(product_name, show_all)