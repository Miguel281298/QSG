from PyQt6.QtWidgets import QDialog

from controllers.dashboard.admin.dialog_controller import DialogController
from services.sales_service import SalesService

from utils.builders import fill_table
from utils.reports import export_report

class SalesHistoryController:
    def __init__(self, view):
        self.view = view
        self.service = SalesService()
        
        self.setup_connections()
        self.load_combobox()
        self.filter_sales()
        
    def setup_connections(self):
        self.view.filter_fields["btn_filter"].clicked.connect(self.filter_sales)
        self.view.footer_fields["btn_export"].clicked.connect(self.export_report)
    
    def load_combobox(self):
        combo = self.view.filter_fields["type"]
        combo.addItem("Todo", 2)
        combo.addItem("Membresías", 1)
        combo.addItem("Productos", 0)
        
    def filter_sales(self):
        try:
            date_start = self.view.filter_fields["date_start"].date().toString("yyyy-MM-dd")
            date_end = self.view.filter_fields["date_end"].date().toString("yyyy-MM-dd")
            type_sale = self.view.filter_fields["type"].currentData()
        
            params = [date_start, date_end]
            
            sales_data = self.service.get_sales(params, type_sale)

            table_rows = []
            self.data_memberships = []
            self.data_products = []
            self.total_memberships = 0
            self.total_products = 0

            for s in sales_data:
                table_rows.append([s.date, s.hour, s.concept, s.quantity, f"$ {s.price:.2f}", f"$ {s.subtotal:.2f}"])
                row_data = [s.date, s.hour, s.concept, s.quantity, s.price, s.subtotal]
                
                if s.type_sale == 1:
                    self.data_memberships.append(row_data)
                    self.total_memberships += s.subtotal
                elif s.type_sale == 0:
                    self.data_products.append(row_data)
                    self.total_products += s.subtotal    
            self.total_sales = self.total_memberships + self.total_products
            
            fill_table(self.view.history_table, table_rows)
            self.view.update_totals(self.total_sales, self.total_memberships, self.total_products) 
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los datos", "error")
        
    def export_report(self):
        try:
            dialog_controller = DialogController(self.view, mode='filename')
            if dialog_controller.execute()== QDialog.DialogCode.Accepted:
                filename = dialog_controller.view.input.text() + ".xlsx"
                export_report(
                    filename,
                    self.data_memberships,
                    self.data_products,
                    [],
                    {'total': self.total_sales, 'memberships': self.total_memberships, 'products': self.total_products},
                    1100)
                self.view.show_message("Éxito", "Reporte exportado exitosamente")
        except Exception:
            self.view.show_message("Error", "No se pudo generar el archivo", "error")