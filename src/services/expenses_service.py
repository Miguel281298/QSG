from models.expenses_model import *

class ExpensesService:
    def get_expenses(self, date_start, date_end):
        return get_expenses_from_db(date_start, date_end)
    
    def get_name_expenses(self):
        return get_name_expense_from_db()