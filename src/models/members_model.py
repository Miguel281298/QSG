from models.database import get_connection
from models.member import Member
from models.service import Service

from datetime import date

def get_all_services():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM services")
        rows = cursor.fetchall()
        return [Service.from_row(row) for row in rows]
    finally:
        conn.close()
        
def get_all_members():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        date_today = date.today()
        
        query = """ SELECT m.id, m.name, m.lastname, s.name AS service, ms.date_end,
            CASE 
                WHEN julianday(ms.date_end) < julianday(?) THEN 'Vencido'
                ELSE CAST(julianday(ms.date_end) - julianday(?) AS INTEGER)
            END AS expiration
        FROM members AS m
        JOIN membership AS ms ON m.id = ms.member_id
        JOIN services AS s ON ms.service_id = s.id
        WHERE ms.date_end = (
            SELECT MAX(ms2.date_end)
            FROM membership AS ms2
            WHERE ms2.member_id = m.id) """
        cursor.execute(query, (date_today, date_today))
        rows = cursor.fetchall()
        return [Member.from_row(row) for row in rows]
    finally:
        conn.close()