from PyQt6.QtWidgets import QDialog
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QDate, Qt

from controllers.dashboard.admin.dialog_controller import DialogController
from services.expenses_service import ExpensesService
from services.report_service import ReportService

from utils.builders import fill_table
from utils.components import create_date_edit
from utils.reports import export_excel
from utils.resources import resource_path
from views.pages.admin.graph_view import GraphDialog

class ExpensesController:
    def __init__(self, view):
        self.view = view
        self.service = ExpensesService()
        self.hidden_keys = ["id"]
        self.actions = [(QIcon(str(resource_path("edit.png"))), self.handle_edit)]
        self.editable = False
        
        self.setup_connections()
        self.load_combobox()
        self.filter_expenses()
        
    def setup_connections(self):
        self.view.filter_fields["btn_filter"].clicked.connect(self.filter_expenses)
        self.view.expense_fields["btn_register"].clicked.connect(self.register_expense)
        self.view.expense_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.footer_fields["btn_export"].clicked.connect(self.export_report)
        self.view.footer_fields["btn_graph"].clicked.connect(self.show_graph)
    
    def load_combobox(self):
        combo = self.view.expense_fields["expenses"]
        try:
            expenses = self.service.get_name_expenses()
            combo = self.view.expense_fields["expenses"]
            combo.clear()
            combo.addItem("Selecciona o escribe el gasto")
            for expense in expenses:
                combo.addItem(expense.name)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los productos", "error")
    
    def filter_expenses(self):
        try:
            self.date_start = self.view.filter_fields["date_start"].date().toString("yyyy-MM-dd")
            self.date_end = self.view.filter_fields["date_end"].date().toString("yyyy-MM-dd")
            
            self.expenses_data = self.service.get_expenses(self.date_start, self.date_end)
            table_rows = []
            self.total_expenses = 0.0
            
            for e in self.expenses_data:
                table_rows.append([e.id, e.date, e.name, f"$ {e.total:.2f}"])
                self.total_expenses += e.total
                
            fill_table(self.view.history_table, table_rows, self.actions, hidden_keys=self.hidden_keys)
            self.view.update_total(self.total_expenses) 
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los datos", "error")
    
    def register_expense(self):
        try:
            name = self.view.expense_fields["expenses"].currentText() if self.view.expense_fields["expenses"].currentIndex() != 0 else None
            total = self.view.expense_fields["total"].text().strip()
            date = self.view.expense_fields["date"].date().toString("yyyy-MM-dd")
            
            expense = {"name": name, "total": total, "date": date}
            
            if not self.editable:
                self.service.register_expense(expense)
                self.view.show_message("Éxito", "Registrado Exitosamente")
                if self.date_start <= date <= self.date_end:
                    self.refresh_expenses_display()
                self.load_combobox()
                self.view.clean_expense_fields()
            else: 
                self.edit_expense(expense)
                
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", "No se pudo registrar el gasto", "error")
    
    def handle_edit(self, row_index):
        try:
            table = self.view.history_table
            table.selectRow(row_index)

            self.id = table.item(row_index, 0).data(Qt.ItemDataRole.UserRole)["id"]
            date = table.item(row_index, 0).text()
            concept = table.item(row_index, 1).text()
            index = self.view.expense_fields["expenses"].findText(concept)
            price = table.item(row_index, 2).text().replace("$", "").strip()
            
            qdate = QDate.fromString(date, "yyyy-MM-dd")

            if qdate.isValid():
                date_edit_widget = self.view.expense_fields["date"]
                date_edit_widget.setDate(qdate)
                                
            # self.view.expense_fields["date"].setDate(date)
            self.view.expense_fields["expenses"].setCurrentIndex(index)
            self.view.expense_fields["total"].setText(price)

            self.editable = True
            self.view.edition_mode()
        except Exception:
            self.view.show_message("Error", "Problemas al cargar los datos", "error")
    
    def edit_expense(self, expense):
        try:
            selected_items = self.view.history_table.selectedItems()
            if not selected_items:
                return
            
            expense["id"] = self.id            
            action = self.view.confirm_action()
            
            if action:
                self.service.register_expense(expense, self.editable)
                self.refresh_expenses_display()
                self.view.show_message("Éxito", "Gasto Actualizado")
                self.view.registration_mode()
                self.view.clean_expense_fields()
                self.cancel()
                
        except ValueError as e:
            self.view.show_message("Validacion", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo editar el gasto {str(e)}", "error")
    
    def refresh_expenses_display(self):
        self.view.clean_expense_fields()
        self.filter_expenses()
        self.editable = False
        # self.total_expenses += total_last_expense
        # self.view.update_total(self.total_expenses)
    
    def cancel(self):
        self.editable = False
        self.view.registration_mode()
        self.view.clean_expense_fields()
        self.load_combobox()
    
    def export_report(self):
        try:
            dialog_controller = DialogController(self.view, mode='filename')
            if dialog_controller.execute() == QDialog.DialogCode.Accepted:
                filename = dialog_controller.view.input.text()
                prev_month = QDate.fromString(self.date_start, "yyyy-MM-dd")
                
                report_data = ReportService.build_report_data(
                    expenses_data=self.expenses_data,
                    total_expenses=self.total_expenses,
                    date_start=self.date_start,
                    date_end=self.date_end
                )
                
                export_excel(report_data, prev_month, filename)
                self.view.show_message("Éxito", "Reporte exportado exitosamente")
        except Exception:
            self.view.show_message("Error", "No se pudo generar el archivo", "error")
    
    def show_graph(self):
        try:
            report_data = ReportService.build_report_data(
                expenses_data=self.expenses_data,
                total_expenses=self.total_expenses,
                date_start=self.date_start,
                date_end=self.date_end
            )
            
            dialog = GraphDialog(
                self.view, 
                sales_data=report_data['sales'],
                expenses_data=report_data['expenses'],
                views=["Gastos totales", "Ventas totales y Gastos", "Ventas por categoría y Gastos"]
            )
            dialog.exec()
        except Exception:
            self.view.show_message("Error", "No se pudo generar la gráfica", "error")