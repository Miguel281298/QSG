from services.sales_service import SalesService
from utils.builders import add_row_to_table

class SalesController:
    def __init__(self, view):
        self.view = view
        self.service = SalesService()
        
        self.setup_connections()
        self.load_products()
        self.load_sales()
        
    def setup_connections(self):
        self.view.membership_fields["member_id"].returnPressed.connect(self.search_member)
        self.view.membership_fields["member_id"].textEdited.connect(self.view.clean_membership_fields)
        self.view.membership_fields["btn_pay"].clicked.connect(self.register_membership_payment)
        
        self.view.product_fields["product"].currentTextChanged.connect(self.search_product)
        self.view.product_fields["quantity"].valueChanged.connect(self.update_total)
        self.view.product_fields["btn_sale"].clicked.connect(self.register_products_payment)
        
    def load_products(self):
        products = self.service.get_all_products()
        combo = self.view.product_fields["product"]

        combo.clear()
        combo.addItem("----- Seleccionar producto -----")

        for product in products:
            combo.addItem(product.name, product)
            
    def load_sales(self):
        sales_data = self.service.get_all_sales()
        if sales_data:
            table_rows = []
            for sale in sales_data:
                table_rows.append([sale.concept, sale.quantity,
                f"${sale.price:.2f}", f"${sale.subtotal:.2f}"])
            from utils.builders import fill_table
            fill_table(self.view.sales_table, table_rows)

    def search_member(self):
        member_id = self.view.membership_fields["member_id"].text()
        if self.service.find_member(member_id):
            member = self.service.get_member_info(member_id)
            self.view.display_member(member)
        else:
            self.view.show_message("Error", "Miembro inexistente")

    def search_product(self):
        product = self.view.product_fields["product"].currentData()
        if not product:
            self.view.clean_product_fields()
            return
        product.total = self.service.calculate_total(product.price, min(1, product.stock))
        self.view.display_product(product)
    
    def update_total(self):
        if self.view.product_fields["product"].currentIndex() != 0:
            price = float(self.view.product_fields["price"].text().replace("$", "").strip())
            quantity = self.view.product_fields["quantity"].value()
            total = self.service.calculate_total(price, quantity)
            self.view.update_total_label(total)

    def register_membership_payment(self):
        member_id = self.view.membership_fields["member_id"].text()
        service_name = self.view.membership_fields["service"].text()
        if self.service.pay_membership(member_id, service_name):
            self.view.show_message("Éxito", "Pago registrado")
            self.view.membership_fields["member_id"].setText("")
            self.view.clean_membership_fields()
            last_sale = self.service.get_last_sale()
            add_row_to_table(self.view.sales_table, [last_sale.concept, last_sale.quantity, f"${last_sale.price:.2f}", f"${last_sale.subtotal:.2f}"])

    def register_products_payment(self):
        product = self.view.product_fields["product"].currentData()
        quantity = self.view.product_fields["quantity"].value()
        
        if quantity == 0:
            self.view.show_message("Error", "Stock insuficiente", type_="error")
            return

        if self.service.pay_product(product.id, quantity):
            self.view.show_message("Éxito", "Venta registrada")
            if product.id != 1:
                product.stock -= quantity
            self.view.product_fields["product"].setCurrentIndex(0)
            last_sale = self.service.get_last_sale()
            add_row_to_table(self.view.sales_table, [last_sale.concept, last_sale.quantity, f"${last_sale.price:.2f}", f"${last_sale.subtotal:.2f}"])