from models.expenses_model import *

from datetime import date

class ExpensesService:
    def get_expenses(self, date_start, date_end):
        return get_expenses_from_db(date_start, date_end)
    
    def get_name_expenses(self):
        return get_name_expense_from_db()
    
    def register_expense(self, expense, editable=False):
        if not expense:
            raise ValueError("Campos invalidos")
        
        if not expense["name"]:
            raise ValueError("No se ha seleccionado el concepto")
        
        if not expense["total"]:
            raise ValueError("Monto vacio")
        
        date_today = str(date.today())
        
        if expense["date"] > date_today:
            raise ValueError("La fecha no puede ser mayor a la actual")
        
        try:
            expense["total"] = float(expense["total"])
        except:
            raise ValueError("Precio inválido")
        if expense["total"] <= 0:
            raise ValueError("El Monto debe que ser mayor que 0")
        
        if editable:
            return edit_expense_from_db(expense)
        return register_expense_from_db(expense)