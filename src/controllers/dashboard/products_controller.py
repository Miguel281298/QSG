from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import Qt

from services.products_service import ProductsService
from utils.builders import fill_table, add_row_to_table
from utils.resources import resource_path

class ProductsController:
    def __init__(self, view, on_product_cb=None, on_service_cb=None, on_membership_cb=None, on_member_cb=None):
        self.view = view
        self.service = ProductsService()
        self.on_product_cb = on_product_cb
        self.on_service_cb = on_service_cb
        self.on_membership_cb = on_membership_cb
        self.on_member_cb = on_member_cb
        self.editable = False
        self.id = None
        self.hidden_keys = ["id", "status", "is_service", "from_service"]
        self.edit_icon = QIcon(str(resource_path("edit.png")))
        self.hide_icon = QIcon(str(resource_path("hide.png")))
        self.show_icon = QIcon(str(resource_path("show.png")))

        self.setup_connections()
        self.load_combobox()
        self.load_table()
    
    def load_table(self):
        self.load_products()
        self.load_services()
        self.view.products_table.scrollToTop()
        self.search_product()

    def setup_connections(self):
        self.view.product_fields["type"].currentTextChanged.connect(self.clasify_product)
        self.view.product_fields["btn_register"].clicked.connect(self.register)
        self.view.product_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.search_fields["item_data"].returnPressed.connect(self.search_product)
        self.view.search_fields["btn_search"].clicked.connect(self.search_product)
        self.view.search_fields["show_inactive"].clicked.connect(self.search_product)
        
    def load_combobox(self):
        combo = self.view.product_fields["type"]
        combo.addItem("------- Seleccionar el tipo -------")
        combo.addItem("Producto", 0)
        combo.addItem("Servicio", 1)

    def load_products(self):
        try:
            products_data = self.service.get_all_products()
            data = []
            row_colors = []
            status_icons = {
                1: self.hide_icon,
                0: self.show_icon
            }
            actions = [(self.edit_icon, self.handle_edit), (status_icons, self.handle_hide)]
            for p in products_data:
                data.append([p.id, p.is_active, 0, 0, "Producto", p.name, f"${p.price:.2f}", f"{p.stock} unidades"])
                if p.stock > 0:
                    row_colors.append(None)
                else:
                    row_colors.append(QColor(200, 50, 50))
            fill_table(self.view.products_table, data, actions, row_colors, hidden_keys=self.hidden_keys)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los productos", "error")
    
    def load_services(self):
        try:
            services_data = self.service.get_all_services()
            row = self.view.products_table.rowCount()
            status_icons = {
                1: self.hide_icon,
                0: self.show_icon
            }
            actions = [(self.edit_icon, self.handle_edit), (status_icons, self.handle_hide)]
            for s in services_data:
                row_data = [s.id, s.is_active, s.is_service, 1, "Servicio", s.name, f"${s.price:.2f}", f"{s.duration} días"]
                add_row_to_table(self.view.products_table, row_data, row, actions, hidden_keys=self.hidden_keys)
                row += 1
        except Exception:
            self.view.show_message("Error", f"No se pudieron cargar los servicios", "error")
    
    def clasify_product(self):
        item_type = self.view.product_fields["type"].currentData()
        if item_type:
            self.view.title.setText("Registro de Servicio")
            self.view.product_fields["label"].setText("Vigencia")
            self.view.product_fields["quantity"].setPlaceholderText("Ingrese los días de duración")
        else:
            self.view.title.setText("Registro de Producto")
            self.view.product_fields["label"].setText("Stock")
            self.view.product_fields["quantity"].setPlaceholderText("Piezas disponibles")
    
    def register(self):
        try:
            name = self.view.product_fields["name"].text().strip()
            kind = self.view.product_fields["type"].currentText() if self.view.product_fields["type"].currentIndex() != 0 else None
            price = self.view.product_fields["price"].text().strip()
            quantity = self.view.product_fields["quantity"].text().strip()
            
            item = {"name": name, "type": kind, "price": price, "quantity": quantity}
            
            if not self.editable:
                new_item = self.service.validations_item(item)
                if item["type"] == "Producto":
                    self.view.show_message("Éxito", "Producto Registrado")
                    row_index = self.service.get_row_index() - 1
                    
                    if self.on_product_cb:
                        self.on_product_cb()
                    
                elif item["type"] == "Servicio":
                    self.view.show_message("Éxito", "Servicio Registrado")
                    row_index = self.view.products_table.rowCount()
                    
                    if self.on_service_cb:
                        self.on_service_cb()
                
                self.refresh_products_display(new_item, item["type"], row_index)
                self.view.clean_product_fields()
            
            else:
                if item["type"] == "Producto":
                    self.edition(item)
                elif item["type"] == "Servicio":
                    self.edition(item)
        
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", "Problemas con la conexión " + str(e), "error")
            
    def handle_edit(self, row_index):
        try:
            table = self.view.products_table
            table.selectRow(row_index)

            hidden_data = table.item(row_index, 0).data(Qt.ItemDataRole.UserRole)
            self.id = hidden_data["id"]
            item_type = hidden_data["is_service"]
            name = table.item(row_index, 1).text()
            index = self.view.product_fields["type"].findData(item_type)
            price = table.item(row_index, 2).text().replace("$", "").strip()
            quantity = table.item(row_index, 3).text().split()[0]

            self.view.product_fields["name"].setText(name)
            self.view.product_fields["type"].setCurrentIndex(index)
            self.view.product_fields["type"].setEnabled(False)
            self.view.product_fields["price"].setText(price)
            if self.id == 1 and hidden_data["from_service"] == 0:
                self.view.product_fields["name"].setEnabled(False)
                self.view.product_fields["quantity"].setText("N/A")
                self.view.product_fields["quantity"].setEnabled(False)
            else:
                self.view.product_fields["name"].setEnabled(True)
                self.view.product_fields["quantity"].setText(quantity)
                self.view.product_fields["quantity"].setEnabled(True)

            self.editable = True
            self.view.edition_mode("Producto" if item_type == 0 else "Servicio")
        except Exception:
            self.view.show_message("Error", "Problemas al obtener los datos del producto", "error")
    
    def handle_hide(self, row_index):
        try:
            item = self.view.products_table.item(row_index, 0)
            if not item:
                raise ValueError("Fila vacia o no seleccionada")
            
            item_data = item.data(Qt.ItemDataRole.UserRole)
            if item_data["id"] == 1 and not item_data["from_service"]:
                self.view.show_message("Informacion", "Este producto no puede ser ocultado")
                return
            
            new_status = 0 if item_data["status"] == 1 else 1
            if item_data["is_service"] == 0 and not item_data["from_service"]:
                success = self.service.update_product_status(item_data["id"], new_status)
            else:
                success = self.service.update_service_status(item_data["id"], new_status)
            
            if success:
                item_data["status"] = new_status
                item.setData(Qt.ItemDataRole.UserRole, item_data)
                
                status_icons = {1: self.hide_icon, 0: self.show_icon}
                new_icon = status_icons[new_status]
                
                last_col = self.view.products_table.columnCount() - 1
                btn = self.view.products_table.cellWidget(row_index, last_col)
                if btn:
                    btn.setIcon(new_icon)
                
                msg = "Elemento Ocultado" if new_status == 0 else "Elemento Activado"
                self.view.show_message("Informacion", msg)
                
                if self.on_product_cb:
                    self.on_product_cb()
                if self.on_service_cb and self.on_member_cb:
                    self.on_service_cb()
                    self.on_member_cb()
                self.search_product()
        except Exception as e:
            self.view.show_message("Error", f"No se pudo ocultar el producto {str(e)}", "error")

    def edition(self, item, empty=False):
        try:
            selected_items = self.view.products_table.selectedItems()
            if not selected_items:
                return
                
            row_index = selected_items[0].row()
            item["id"] = self.id

            action = self.view.confirm_edition()
            
            if action == "edit":
                updated_item = self.service.validations_item(item, self.editable)
                if item["type"] == "Producto":
                    empty = str(updated_item.stock) == "0"
                    data = ["Producto", updated_item.name, f"${updated_item.price:.2f}", f"{updated_item.stock} unidades"]
                    self.view.show_message("Éxito", "Producto Actualizado")
                    if self.on_product_cb:
                        self.on_product_cb()
                        
                elif item["type"] == "Servicio":
                    data = ["Servicio", updated_item.name, f"${updated_item.price:.2f}", f"{updated_item.duration} días"]
                    self.view.show_message("Éxito", "Servicio Actualizado")
                    if self.on_service_cb:
                        self.on_service_cb()
                    if self.on_membership_cb:
                        self.on_membership_cb()
                
                self.view.update_row_data(row_index, data, empty)
                
                self.editable = False
                self.id = None
                self.view.registration_mode()
                self.view.clean_product_fields()
                
        except ValueError as e:
            self.view.show_message("Validacion", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo terminar la edicion {str(e)}", "error")
    
    def refresh_products_display(self, last_item, from_service, row_index, row_color=None):
        if last_item.is_service == 0:
            row_color = QColor(200, 50, 50) if last_item.stock == 0 else None
        add_row_to_table(self.view.products_table, 
                         [last_item.id, 
                          last_item.is_active,
                          last_item.is_service,
                          1 if from_service == "Servicio" else 0,
                          "Producto" if last_item.is_service == 0 else "Servicio",
                          last_item.name, 
                          f"${last_item.price:.2f}", 
                          f"{last_item.stock} unidades" if last_item.is_service == 0 else f"{last_item.duration} días"],
                         row_index,
                         [(self.edit_icon, self.handle_edit), (self.hide_icon, self.handle_hide)],
                         row_color,
                         hidden_keys=self.hidden_keys)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.view.registration_mode()
        self.view.clean_product_fields()
        
    def search_product(self):
        text = self.view.search_fields["item_data"].text()
        show_all = self.view.search_fields["show_inactive"].isChecked()
        self.view.search_product(text, show_all)