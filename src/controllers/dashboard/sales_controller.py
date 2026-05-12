from services.sales_service import SalesService
from utils.builders import fill_table, add_row_to_table

class SalesController:
    def __init__(self, view, on_stock_change=None):
        self.daily_total = 0.0
        self.view = view
        self.service = SalesService()
        self.on_stock_change = on_stock_change
        
        self.setup_connections()
        self.load_products()
        self.load_sales()
        
    def setup_connections(self):
        self.view.membership_fields["member_id"].returnPressed.connect(self.search_member)
        self.view.membership_fields["member_id"].textEdited.connect(self.view.clean_membership_fields)
        self.view.membership_fields["btn_pay"].clicked.connect(self.register_membership_payment)
        
        self.view.product_fields["product"].currentTextChanged.connect(self.search_product)
        self.view.product_fields["quantity"].valueChanged.connect(self.update_subtotal)
        self.view.product_fields["btn_sale"].clicked.connect(self.register_products_payment)
    
    def check_data(self, data):
        if data is None:
            self.view.show_message("Error", "Ocurrió un error inesperado")
            return False
        return True
    
    def load_products(self):
        products = self.service.get_all_products()
        combo = self.view.product_fields["product"]
        combo.clear()
        combo.addItem("----- Seleccionar producto -----")
        if self.check_data(products):
            for product in products:
                combo.addItem(product.name, product)
            
    def load_sales(self):
        sales_data = self.service.get_all_sales()
        if self.check_data(sales_data):
            table_rows = [[s.concept, s.quantity, f"${s.price:.2f}", 
                               f"${s.subtotal:.2f}"] for s in sales_data]
            self.daily_total = sum(s.subtotal for s in sales_data)
            fill_table(self.view.sales_table, table_rows)
        self.view.update_daily_total(self.daily_total)

    def search_member(self):
        member_id = self.view.membership_fields["member_id"].text()
        if self.service.find_member(member_id) and self.check_data(member_id):
            member = self.service.get_member_info(member_id)
            self.view.display_member(member)
        else:
            self.view.show_message("Error", "Miembro inexistente")

    def search_product(self):
        product = self.view.product_fields["product"].currentData()
        if not product:
            self.view.clean_product_fields()
            return
        product.total = self.service.calculate_subtotal(product.price, min(1, product.stock))
        self.view.display_product(product)
    
    def update_subtotal(self):
        if self.view.product_fields["product"].currentIndex() != 0:
            price = float(self.view.product_fields["price"].text().replace("$", "").strip())
            quantity = self.view.product_fields["quantity"].value()
            total = self.service.calculate_subtotal(price, quantity)
            self.view.update_subtotal_label(total)
            
    def refresh_sales_display(self, sale_id=None):
        if sale_id is None:
            self.load_sales()
        else:
            last_sale = self.service.get_last_sale(sale_id)
            if self.check_data(last_sale):
                add_row_to_table(
                    self.view.sales_table, 
                    [last_sale.concept, last_sale.quantity, f"${last_sale.price:.2f}", f"${last_sale.subtotal:.2f}"],
                    0)
                self.daily_total += last_sale.subtotal
                self.view.update_daily_total(self.daily_total)

    def register_membership_payment(self):
        member_id = self.view.membership_fields["member_id"].text()
        service_name = self.view.membership_fields["service"].text()
        sale_id = self.service.pay_membership(member_id, service_name)
        if self.check_data(sale_id):
            self.view.show_message("Éxito", "Pago registrado")
            self.view.membership_fields["member_id"].setText("")
            self.view.clean_membership_fields()
            self.refresh_sales_display(sale_id)

    def register_products_payment(self):
        product = self.view.product_fields["product"].currentData()
        quantity = self.view.product_fields["quantity"].value()
        
        if quantity == 0:
            self.view.show_message("Error", "Stock insuficiente", type_="error")
            return

        sale_id = self.service.pay_product(product.id, quantity)
        if self.check_data(sale_id):
            self.view.show_message("Éxito", "Venta registrada")
            if not product.is_service:
                product.stock -= quantity
            self.view.product_fields["product"].setCurrentIndex(0)
            self.load_products()
            self.refresh_sales_display(sale_id)
            
            if self.on_stock_change:
                self.on_stock_change()
                
    def reload_products(self):
        self.view.product_fields["product"].setCurrentIndex(0)
        self.load_products()