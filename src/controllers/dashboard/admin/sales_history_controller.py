from services.sales_service import SalesService
from utils.builders import fill_table

class SalesHistoryController:
    def __init__(self, view):
        self.view = view
        self.service = SalesService()
        
        self.setup_connections()
        self.load_combobox()
        self.filter_sales()
        
    def setup_connections(self):
        self.view.filter_fields["btn_filter"].clicked.connect(self.filter_sales)
    
    def load_combobox(self):
        combo = self.view.filter_fields["type"]
        combo.addItem("Todo", 2)
        combo.addItem("Membresías", 1)
        combo.addItem("Productos", 0)
        
    def filter_sales(self):
        date_start = self.view.filter_fields["date_start"].date().toString("yyyy-MM-dd")
        date_end = self.view.filter_fields["date_end"].date().toString("yyyy-MM-dd")
        type_sale = self.view.filter_fields["type"].currentData()
    
        params = [date_start, date_end]
        
        sales_data = self.service.get_sales(params, type_sale)
        table_rows = [[s.date, s.hour, s.concept, s.quantity, f"$ {s.price:.2f}", f"$ {s.subtotal:.2f}"] for s in sales_data]
        self.data_memberships = [[s.date, s.hour, s.concept, s.quantity, s.price, s.subtotal] for s in sales_data if s.type_sale == 1]
        self.data_products = [[s.date, s.hour, s.concept, s.quantity, s.price, s.subtotal] for s in sales_data if s.type_sale == 0]
        
        self.total_memberships = sum(s.subtotal if s.type_sale == 1 else 0 for s in sales_data)
        self.total_products = sum(s.subtotal if s.type_sale == 0 else 0 for s in sales_data)
        self.total = self.total_memberships + self.total_products
        fill_table(self.view.history_table, table_rows)
        self.view.update_totals(self.total, self.total_memberships, self.total_products)