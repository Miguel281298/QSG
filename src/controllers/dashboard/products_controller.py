from PyQt6.QtGui import QIcon

from services.products_service import ProductsService
from utils.builders import fill_table, add_row_to_table

class ProductsController:
    def __init__(self, view, on_sale_callback=None):
        self.view = view
        self.service = ProductsService()
        self.on_sale_callback = on_sale_callback
        self.editable = False
        self.id = None
        self.edit_icon = QIcon("resource/edit.png")

        self.setup_connections()
        self.load_products()
        self.load_combobox()

    def setup_connections(self):
        self.view.product_fields["btn_register"].clicked.connect(self.register_product)
        self.view.product_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.search_fields["product_name"].returnPressed.connect(self.search_product)
        self.view.search_fields["btn_search"].clicked.connect(self.search_product)

    def check_data(self, data):
        if data is None:
            self.view.show_message("Error", "Ocurrió un error inesperado")
            return False
        return True

    def load_combobox(self):
        combo = self.view.product_fields["type"]
        combo.addItem("----- Seleccionar el tipo -----")
        combo.addItem("Servicio")
        combo.addItem("Producto")

    def load_products(self):
        products_data = self.service.get_all_products()
        if self.check_data(products_data):
            data = [[m.name, f"${m.price:.2f}", f"{m.stock} unidades"] for m in products_data]
            fill_table(self.view.products_table, data, self.edit_icon, self.handle_edit, 3)

    def handle_edit(self, row_index):
        table = self.view.products_table
        
        table.selectRow(row_index)

        self.id = table.item(row_index, 0).text()
        product_name = table.item(row_index, 1).text()
        product_price = table.item(row_index, 2).text()
        product_stock = table.item(row_index, 3).text()

        self.view.product_fields["name"].setText(product_name)
        self.view.product_fields["price"].setText(product_price)
        self.view.product_fields["stock"].setText(product_stock)

        self.editable = True

    def edit_product(self, product):
        selected_items = self.view.products_table.selectedItems()
        if not selected_items:
            return
            
        row_index = selected_items[0].row()
        product_id = self.view.products_table.item(row_index, 0).text()

        action = self.view.confirm_edition()
        
        if action == "edit":
            updated_product = self.service.edit_product(product_id, product)
            if self.check_data(updated_product): 
                self.view.show_message("Éxito", "Producto Actualizado")
                self.view.update_row_data(row_index, updated_product)
                if self.on_sale_callback:
                    self.on_sale_callback()

        if action == "cancel":
            return
        self.editable = False
        self.id = None
        self.view.clean_product_fields()
        self.view.product_fields["type"].setCurrentIndex(0)

    def register_product(self):
        try:
            product = {"name": self.view.product_fields["name"].text(),
                       "price": self.view.product_fields["price"].text(),
                       "stock": self.view.product_fields["stock"].text()}
            if not self.editable:
                product = self.service.register_product(product)
                if self.check_data(product):
                    self.view.show_message("Éxito", "Producto Registrado")
                    self.refresh_products_display(self.service.get_last_product(product.id))
                    if self.on_sale_callback:
                        self.on_sale_callback(product)
            else:
                self.edit_product(product)
        except:
            self.view.show_message("Error", "Datos faltantes o problemas con la conexión")
    
    def refresh_products_display(self, last_product):
        add_row_to_table(self.view.products_table, 
                         [last_product.name, 
                          last_product.price, 
                          last_product.stock],
                         self.view.products_table.rowCount(), 
                         self.edit_icon, self.handle_edit)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.change_service = None
        self.view.clean_product_fields()
        self.view.product_fields["type"].setCurrentIndex(0)
    
    def search_product(self):
        self.view.search_product(self.view.search_fields["product_name"].text())