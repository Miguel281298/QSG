from services.expenses_service import ExpensesService

from utils.builders import fill_table

class ExpensesController:
    def __init__(self, view):
        self.view = view
        self.service = ExpensesService()
        
        self.setup_connections()
        self.load_combobox()
        self.filter_expenses()
        
    def setup_connections(self):
        self.view.filter_fields["btn_filter"].clicked.connect(self.filter_expenses)
        self.view.expense_fields["btn_register"].clicked.connect(self.register_expense)
        self.view.expense_fields["btn_cancel"].clicked.connect(self.cancel)
    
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
            
            expensives = self.service.get_expenses(self.date_start, self.date_end)
            table_rows = []
            self.total_expenses = 0.0
            for e in expensives:
                table_rows.append([e.date, e.name, f"$ {e.total:.2f}"])
                self.total_expenses += e.total
                
            fill_table(self.view.history_table, table_rows)
            self.view.update_total(self.total_expenses) 
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los datos", "error")
    
    def register_expense(self):
        try:
            name = self.view.expense_fields["expenses"].currentText() if self.view.expense_fields["expenses"].currentIndex() != 0 else None
            total = self.view.expense_fields["total"].text().strip()
            date = self.view.expense_fields["date"].date().toString("yyyy-MM-dd")
            
            expense = {"name": name, "total": total, "date": date}
            
            self.service.register_expense(expense)
            self.view.show_message("Éxito", "Registrado Exitosamente")
            if self.date_start <= date <= self.date_end:
                self.refresh_expenses_display(expense["total"])
            self.load_combobox()
            self.view.clean_expense_fields()
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", "No se pudo registrar el gasto", "error")
    
    def refresh_expenses_display(self, total_last_expense):
        self.filter_expenses()
        self.total_expenses += total_last_expense
        self.view.update_total(self.total_expenses)
    
    def cancel(self):
        self.view.clean_expense_fields()