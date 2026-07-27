from models.database import get_connection
from models.expense import Expense

def get_expenses_from_db(date_start, date_end):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT name, total, date FROM expenses WHERE date BETWEEN ? AND ? """
        cursor.execute(query, (date_start, date_end))
        rows = cursor.fetchall()
        return [Expense.from_row(row) for row in rows]
    
def get_name_expense_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT DISTINCT name FROM expenses """
        cursor.execute(query)
        rows = cursor.fetchall()
        return [Expense.from_row(row) for row in rows]