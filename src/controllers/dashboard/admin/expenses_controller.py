from services.sales_service import SalesService

class ExpensesController:
    def __init__(self, view):
        self.view = view
        self.service = SalesService()
        
        self.load_combobox()
    
    def load_combobox(self):
        combo = self.view.expense_fields["expenses"]
        combo.addItem("Selecciona o escribe el gasto")