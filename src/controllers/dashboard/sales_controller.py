from PyQt6.QtCore import QDate

from services.sales_service import SalesService
from services.report_service import ReportService

from utils.builders import fill_table, add_row_to_table
from utils.reports import get_report_file_path, export_excel

class SalesController:
    def __init__(self, view, on_stock_change=None, on_membership_renewal=None, on_sale_history=None):
        self.total = 0.0
        self.view = view
        self.service = SalesService()
        self.on_stock_change = on_stock_change
        self.on_membership_renewal = on_membership_renewal
        self.on_sale_history = on_sale_history

        self.cart = []
        self.mode_cart = False
        
        self.setup_connections()
        self.load_products()
        self.load_sales()
        self.export_monthly_report()
    
    def setup_connections(self):
        self.view.membership_fields["member_id"].returnPressed.connect(self.search_member)
        self.view.membership_fields["member_id"].textEdited.connect(self.view.clean_membership_fields)
        self.view.membership_fields["btn_pay"].clicked.connect(self.register_membership_payment)
        self.view.membership_fields["btn_add"].clicked.connect(self.add_membership_to_cart)
        
        self.view.product_fields["product"].currentTextChanged.connect(self.search_product)
        self.view.product_fields["quantity"].valueChanged.connect(self.update_subtotal)
        self.view.product_fields["btn_sale"].clicked.connect(self.register_products_payment)
        self.view.product_fields["btn_add"].clicked.connect(self.add_product_to_cart)
        
        self.view.btn_cancel.clicked.connect(self.empty_cart)
        self.view.btn_remove.clicked.connect(self.remove_item_from_cart)
        self.view.btn_charge.clicked.connect(self.charge_cart)
    
    def load_products(self):
        try:
            products = self.service.get_all_products()
            combo = self.view.product_fields["product"]
            combo.clear()
            combo.addItem("------ Seleccionar producto ------")
            for product in products:
                combo.addItem(product.name, product)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los productos", "error")
    
    def load_sales(self):
        try:
            sales_data = self.service.get_all_sales()
            table_rows = []
            self.total = 0.0
            for s in sales_data:
                table_rows.append([s.concept, s.quantity, f"${s.price:.2f}", f"${s.subtotal:.2f}"])
                self.total += s.subtotal
            fill_table(self.view.sales_table, table_rows)
            self.view.update_total(self.total)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar las ventas", "error")

    def search_member(self):
        member_id = self.view.membership_fields["member_id"].text()
        if member_id:
            try:
                member = self.service.get_member_info(member_id)
                self.service_active = member.service_active
                self.view.display_member(member, self.mode_cart)
            except ValueError as e:
                self.view.show_message("Error", str(e), "error")
            except Exception:
                self.view.show_message("Error", "Ocurrió un error inesperado", "error")

    def search_product(self):
        try:
            product = self.view.product_fields["product"].currentData()
            if not product:
                self.view.clean_product_fields()
                return
            product.total = self.service.calculate_subtotal(product.price, min(1, product.stock))
            self.view.display_product(product, self.mode_cart)
        except Exception:
            self.view.show_message("Error", "Error al cargar producto", "error")
    
    def update_subtotal(self):
        try:
            if self.view.product_fields["product"].currentIndex() != 0:
                price = float(self.view.product_fields["price"].text().replace("$", "").strip())
                quantity = self.view.product_fields["quantity"].value()
                total = self.service.calculate_subtotal(price, quantity)
                self.view.update_subtotal_label(total)
        except Exception:
            self.view.update_subtotal_label(0)
    
    def refresh_sales_display(self, sale_id=None):
        try:
            if sale_id is None:
                self.load_sales()
                return
            last_sale = self.service.get_last_sale(sale_id)
            add_row_to_table(
                self.view.sales_table, 
                [last_sale.concept, last_sale.quantity, f"${last_sale.price:.2f}", f"${last_sale.subtotal:.2f}"],
                0)
            self.total += last_sale.subtotal
            self.view.update_total(self.total)
        except Exception:
            self.view.show_message("Error", "No se pudo actualizar la tabla", "error")

    def register_membership_payment(self):
        try:
            if not self.service_active:
                self.view.show_message("Informacion", f"Servicio desactivado. Active el servicio o cambie por uno disponible", "info")
                return
            
            member_id = self.view.membership_fields["member_id"].text()
            service_name = self.view.membership_fields["service"].text()
            
            sale_id = self.service.pay_membership(member_id, service_name)
            
            self.view.show_message("Éxito", "Pago registrado")
            self.view.membership_fields["member_id"].setText("")
            self.view.clean_membership_fields()
            self.refresh_sales_display(sale_id)
            
            if self.on_membership_renewal:
                self.on_membership_renewal()
            
            if self.on_sale_history:
                self.on_sale_history()
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "Ocurrió un error inesperado", "error")

    def register_products_payment(self):
        try:
            product = self.view.product_fields["product"].currentData()
            quantity = self.view.product_fields["quantity"].value()
            
            if quantity == 0:
                self.view.show_message("Error", "Stock insuficiente", "error")
                return

            sale_id = self.service.pay_product(product.id, quantity)

            self.view.show_message("Éxito", "Venta registrada")
            self.view.product_fields["product"].setCurrentIndex(0)
            self.load_products()
            self.refresh_sales_display(sale_id)
            
            if self.on_stock_change:
                self.on_stock_change()
            
            if self.on_sale_history:
                self.on_sale_history()
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "Ocurrió un error inesperado", "error")
    
    def reload_products(self):
        self.view.product_fields["product"].setCurrentIndex(0)
        self.load_products()
    
    def activate_cart_buttons(self):
        self.view.btn_cancel.setEnabled(True)
        self.view.btn_remove.setEnabled(True)
        self.view.btn_charge.setEnabled(True)
        self.mode_cart = True
        self.view.membership_fields["btn_pay"].setEnabled(False)
        self.view.product_fields["btn_sale"].setEnabled(False)
        self.view.table_title.setText("Detalle de Venta")
    
    def deactivate_cart_buttons(self):
        self.view.btn_cancel.setEnabled(False)
        self.view.btn_remove.setEnabled(False)
        self.view.btn_charge.setEnabled(False)
        self.mode_cart = False
        self.view.membership_fields["btn_pay"].setEnabled(True)
        self.view.product_fields["btn_sale"].setEnabled(True)
    
    def add_membership_to_cart(self):
        try:
            if not self.service_active:
                self.view.show_message("info", f"Servicio desactivado. Active el servicio o cambie por uno disponible.")
                return
            
            member_id = self.view.membership_fields["member_id"].text()
            service_name = self.view.membership_fields["service"].text()
            
            days_remaining = self.service.get_remaining_days(member_id)
            
            price_text = self.view.membership_fields["total"].text().replace("$", "").strip()
            price = float(price_text) if price_text else 0.0
            
            item_data = {
                "type": "membership",
                "member_id": member_id,
                "service_name": service_name,
                "concept": f"{service_name} (ID: {member_id})",
                "days_remaining": days_remaining,
                "price": price,
                "subtotal": price
            }
            
            if len(self.cart) == 0:
                self.activate_cart_buttons()
                self.view.sales_table.setRowCount(0)
            
            self.cart.insert(0, item_data)
            self.update_cart_total()
            
            add_row_to_table(
                self.view.sales_table,
                [item_data["concept"], 1, f"${item_data['price']:.2f}", f"${item_data['subtotal']:.2f}"],
                0)
            
            self.view.membership_fields["member_id"].setText("")
            self.view.clean_membership_fields()
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo añadir al carrito: {str(e)}", "error")

    def add_product_to_cart(self):
        try:
            product = self.view.product_fields["product"].currentData()
            quantity = self.view.product_fields["quantity"].value()
            
            if quantity > product.stock or quantity == 0:
                self.view.show_message("Error", "Stock insuficiente", "error")
                return
            
            item_data = {
                "type": "product",
                "product_obj": product,
                "product_id": product.id,
                "concept": product.name,
                "quantity": quantity,
                "price": product.price,
                "subtotal": product.price * quantity
            }
            
            product.stock -= quantity
            
            if len(self.cart) == 0:
                self.activate_cart_buttons()
                self.view.sales_table.setRowCount(0)
            
            self.cart.insert(0, item_data)
            self.update_cart_total()
            
            add_row_to_table(
                self.view.sales_table,
                [item_data["concept"], item_data["quantity"], f"${item_data['price']:.2f}", f"${item_data['subtotal']:.2f}"],
                0)
            
            self.view.product_fields["product"].setCurrentIndex(0)
        except Exception as e:
            self.view.show_message("Error", f"No se pudo añadir el producto al carrito: {str(e)}", "error")
    
    def update_cart_total(self):
        self.cart_total = sum(item["subtotal"] for item in self.cart)
        self.view.update_total(self.cart_total)

    def remove_item_from_cart(self):
        selected_row = self.view.sales_table.currentRow()
        if selected_row < 0:
            self.view.show_message("Advertencia", "Seleccione un elemento de la tabla para eliminar", "warning")
            return
        
        item = self.cart[selected_row]
        
        if item["type"] == "product":
            product = item["product_obj"]
            product.stock += item["quantity"]
            
            current_product = self.view.product_fields["product"].currentData()
            if current_product and current_product.id == product.id:
                self.view.product_fields["stock"].setText(str(product.stock))
                self.view.product_fields["quantity"].setRange(min(1, product.stock), product.stock)
        
        self.cart.pop(selected_row)
        self.view.sales_table.removeRow(selected_row)
        if len(self.cart) == 0:
            self.empty_cart()
        else:
            self.update_cart_total()

    def empty_cart(self):
        self.view.show_message("Información", "Se ha vaciado el carrito", "info")
        self.deactivate_cart_buttons()
        self.cart.clear()
        self.load_sales()
        self.view.table_title.setText("Ventas del Día")

    def charge_cart(self):
        try:
            self.cart.reverse()
            self.service.process_cart_checkout(self.cart, self.cart_total)
            self.view.show_message("Éxito", "Cobro realizado correctamente")
            
            self.cart.clear()
            self.deactivate_cart_buttons()
            
            self.load_products()
            self.load_sales()
            if self.on_membership_renewal:
                self.on_membership_renewal()
            
            self.view.table_title.setText("Ventas del Día")
            
            if self.on_stock_change:
                self.on_stock_change()
            if self.on_sale_history:
                self.on_sale_history()
        except Exception as e:
            self.view.show_message("Error", f"No se pudo procesar el cobro: {str(e)}", "error")
    
    def export_monthly_report(self):
        date = QDate.currentDate()
        prev_month = date.addMonths(-1)
        file_path = get_report_file_path(prev_month)
        
        if file_path.exists():
            return
        
        date_start = f"{prev_month.year():04d}-{prev_month.month():02d}-01"
        date_end = f"{prev_month.year():04d}-{prev_month.month():02d}-{prev_month.daysInMonth():02d}"
        
        data = ReportService.build_report_data(date_start=date_start, date_end=date_end)
        export_excel(data, prev_month)