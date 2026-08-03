from PyQt6.QtWidgets import QDialog
from PyQt6.QtCore import QDate

from controllers.dashboard.admin.dialog_controller import DialogController
from services.sales_service import SalesService
from services.report_service import ReportService
from views.pages.admin.graph_view import GraphDialog

from utils.builders import fill_table
from utils.reports import export_excel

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
        self.view.footer_fields["btn_graph"].clicked.connect(self.show_graph)
    
    def load_combobox(self):
        combo = self.view.filter_fields["type"]
        combo.addItem("Todo", 2)
        combo.addItem("Membresías", 1)
        combo.addItem("Productos", 0)
        
    def filter_sales(self):
        try:
            date_start = self.view.filter_fields["date_start"].date().toString("yyyy-MM-dd")
            date_end = self.view.filter_fields["date_end"].date().toString("yyyy-MM-dd")
            self.type_sale = self.view.filter_fields["type"].currentData()
        
            self.params = [date_start, date_end]
            
            self.sales_data = self.service.get_sales(self.params, self.type_sale)
            table_rows = []
            self.total_memberships, self.total_products = 0.0, 0.0

            for s in self.sales_data:
                table_rows.append([s.date, s.hour, s.concept, s.quantity, f"$ {s.price:.2f}", f"$ {s.subtotal:.2f}"])
                
                if s.type_sale == 1:
                    self.total_memberships += s.subtotal
                elif s.type_sale == 0:
                    self.total_products += s.subtotal    
            total_sales = self.total_memberships + self.total_products
            
            fill_table(self.view.history_table, table_rows)
            self.view.update_totals(total_sales, self.total_memberships, self.total_products) 
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los datos", "error")
    
    def export_report(self):
        try:
            dialog_controller = DialogController(self.view, mode='filename')
            if dialog_controller.execute() == QDialog.DialogCode.Accepted:
                filename = dialog_controller.view.input.text()
                prev_month = QDate.fromString(self.params[0], "yyyy-MM-dd")
                
                report_data = ReportService.build_report_data(
                    sales_data=self.sales_data,
                    total_memberships=self.total_memberships,
                    total_products=self.total_products,
                    date_start=self.params[0],
                    date_end=self.params[1],
                    type_sale=self.type_sale
                )
                
                export_excel(report_data, prev_month, filename)
                self.view.show_message("Éxito", "Reporte exportado exitosamente")
        except Exception:
            self.view.show_message("Error", "No se pudo generar el archivo", "error")
    
    def show_graph(self):
        try:
            report_data = ReportService.build_report_data(
                sales_data=self.sales_data,
                total_memberships=self.total_memberships,
                total_products=self.total_products,
                date_start=self.params[0],
                date_end=self.params[1],
                type_sale=self.type_sale
            )
            
            dialog = GraphDialog(
                self.view, 
                sales_data=report_data['sales'],
                expenses_data=report_data['expenses'],
                views=["Ventas por categoria", "Ventas por categoría y Gastos", "Ventas totales", "Ventas totales y Gastos"]
            )
            dialog.exec()
        except Exception:
            self.view.show_message("Error", "No se pudo generar la gráfica", "error")