from models.database import get_connection
from models.member import Member
from models.service import Service

from datetime import date
from dateutil.relativedelta import relativedelta

def get_all_services():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM services")
            rows = cursor.fetchall()
            return [Service.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener servicios: {e}")
        return None
        
def get_all_members():
    try:
        with get_connection() as conn:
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
                WHERE ms2.member_id = m.id)
            ORDER BY m.id """
            cursor.execute(query, (date_today, date_today))
            rows = cursor.fetchall()
            return [Member.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener miembros: {e}")
        return None
    
def register_member(member):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ INSERT INTO members (name, lastname) VALUES (?, ?) """
            cursor.execute(query, (member["name"], member["lastname"]))
            
            member_id = cursor.lastrowid
            date_today = date.today()
            
            if member["duration_service"] == 30:
                date_end = date_today + relativedelta(months=1)
            elif member["duration_service"] == 7:
                date_end = date_today + relativedelta(days=7)
                
            query = """ INSERT INTO sales (date, total) VALUES (?, ?) """
            cursor.execute(query, (date_today, member["price_service"]))
            
            sale_id = cursor.lastrowid
            
            query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (sale_id, member["service_id"], 1, member["price_service"], member["price_service"]))
            
            query = """ INSERT INTO membership (member_id, service_id, date_start, date_end) VALUES (?, ?, ?, ?) """
            cursor.execute(query, (member_id, member["service_id"], date_today, date_end))
            
            conn.commit()
            return sale_id, member_id
    except Exception as e:
        print(f"Error al registrar miembro: {e}")
        conn.rollback()
        return None
        
def get_last_member(member_id):
    try:
        with get_connection() as conn:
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
            WHERE ms.member_id = ? """
            cursor.execute(query, (date_today, date_today, member_id))
            row = cursor.fetchone()
            return Member.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener miembro: {e}")
        return None