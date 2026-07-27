from services.expenses_service import ExpensesService

from utils.builders import fill_table

class ExpensesController:
    def __init__(self, view):
        self.view = view
        self.service = ExpensesService()
        
        self.setup_connections()
        self.load_combobox()
        self.filter_sales()
        
    def setup_connections(self):
        self.view.filter_fields["btn_filter"].clicked.connect(self.filter_sales)
    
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
    
    def filter_sales(self):
        try:
            date_start = self.view.filter_fields["date_start"].date().toString("yyyy-MM-dd")
            date_end = self.view.filter_fields["date_end"].date().toString("yyyy-MM-dd")
            
            self.expenses_data = self.service.get_expenses(date_start, date_end)
            table_rows = []
            self.total_expenses = 0.0
            for e in self.expenses_data:
                table_rows.append([e.date, e.name, f"$ {e.total:.2f}"])
                self.total_expenses += e.total
                
            fill_table(self.view.history_table, table_rows)
            self.view.update_total(self.total_expenses) 
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los datos", "error")