from models.database import get_connection
from models.expense import Expense

def get_expenses_from_db(date_start, date_end):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT id, name, total, date FROM expenses WHERE date BETWEEN ? AND ? ORDER BY date """
        cursor.execute(query, (date_start, date_end))
        rows = cursor.fetchall()
        return [Expense.from_row(row) for row in rows]
    
def get_name_expense_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT DISTINCT name FROM expenses ORDER BY LOWER(name) ASC"""
        cursor.execute(query)
        rows = cursor.fetchall()
        return [Expense.from_row(row) for row in rows]

def register_expense_from_db(expense):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ INSERT INTO expenses (name, total, date) VALUES (?, ?, ?) """
        cursor.execute(query, (expense["name"], expense["total"], expense["date"]))
        conn.commit()

def edit_expense_from_db(expense):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ UPDATE expenses SET name = ?, total = ?, date = ? WHERE id = ? """
            cursor.execute(query, (expense["name"], expense["total"], expense["date"], expense["id"]))
            conn.commit()
        except Exception:
            raise ValueError("No se pudo editar el gasto")