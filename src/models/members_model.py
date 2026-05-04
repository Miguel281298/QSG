from models.database import get_connection
from models.member import Member
from models.service import Service

from datetime import date, datetime
from dateutil.relativedelta import relativedelta

duration = {
    30: relativedelta(months=1),
    31: relativedelta(months=1),
    14: relativedelta(weeks=2),
    15: relativedelta(weeks=2),
    7:  relativedelta(days=7),
    8:  relativedelta(days=7)
}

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
            
            query = """ SELECT m.id, m.name,  m.lastname,  s.name AS service,  ms.date_end,
                CASE 
                    WHEN ms.date_end <= date(?) THEN 'Vencido'    
                    WHEN CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) = 1 THEN '1 día'
                    ELSE CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) || ' días'
                END AS expiration
            FROM members AS m
            JOIN membership AS ms ON m.id = ms.member_id
            JOIN services AS s ON ms.service_id = s.id
            WHERE m.is_active = 1
            AND ms.id = (
                SELECT MAX(ms2.id) 
                FROM membership AS ms2 
                WHERE ms2.member_id = m.id)
            ORDER BY m.id """
            cursor.execute(query, (date_today,date_today, date_today))
            rows = cursor.fetchall()
            return [Member.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener miembros: {e}")
        return None
    
def register_membership(member, id, editable):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            if not editable:
                query = """ INSERT INTO members (name, lastname) VALUES (?, ?) """
                cursor.execute(query, (member["name"], member["lastname"]))
                print("Se inserto miembro")
            else:
                query = """ UPDATE members SET name = ?, lastname = ? WHERE id = ? """
                cursor.execute(query, (member["name"], member["lastname"], id))
                print("Se actualizo miembro")
            
            member_id = id
            date_start = date.today()
            
            days_duration = duration.get(member["duration_service"], relativedelta(days=member["duration_service"]))
            date_end = date_start + days_duration
                
            query = """ INSERT INTO sales (date, total) VALUES (?, ?) """
            cursor.execute(query, (date_start, member["price_service"]))
            sale_id = cursor.lastrowid
            print("Se inserto venta")
            
            query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (sale_id, member["service_id"], 1, member["price_service"], member["price_service"]))
            detail_sale_id = cursor.lastrowid
            print("Se inserto detalle venta")
            
            query = """ INSERT INTO membership (member_id, service_id, detail_sale_id, date_start, date_end) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (member_id, member["service_id"], detail_sale_id, date_start, date_end))
            print("Se inserto miembroship")
            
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
                    WHEN ms.date_end <= date(?) THEN 'Vencido'    
                    WHEN CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) = 1 THEN '1 día'
                    ELSE CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) || ' días'
                END AS expiration
            FROM members AS m
            JOIN membership AS ms ON m.id = ms.member_id
            JOIN services AS s ON ms.service_id = s.id
            WHERE m.id = ?
            ORDER BY ms.id DESC
            LIMIT 1	"""
            cursor.execute(query, (date_today, date_today, date_today, member_id))
            row = cursor.fetchone()
            return Member.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener miembro: {e}")
        return None
    
def edit_member(id, member, is_same_service):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            if not is_same_service:
                query = """ UPDATE details_sale SET service_id = ?, price = ?, subtotal = ?
                WHERE id = (SELECT detail_sale_id FROM membership WHERE member_id = ?
                ORDER BY id DESC LIMIT 1) """
                cursor.execute(query,(member["service_id"], member["price_service"], member["price_service"], id))
                
                query = """ UPDATE sales SET total = (
                    SELECT SUM(subtotal) FROM details_sale WHERE sale_id = (
                        SELECT sale_id FROM details_sale WHERE id = (
                            SELECT detail_sale_id FROM membership WHERE member_id = ? ORDER BY id DESC LIMIT 1)))
                WHERE id = (
                    SELECT sale_id FROM details_sale WHERE id = (
                        SELECT detail_sale_id FROM membership WHERE member_id = ? ORDER BY id DESC LIMIT 1)) """
                cursor.execute(query, (id, id))
                
                query = "SELECT date_start FROM membership WHERE member_id = ? ORDER BY id DESC LIMIT 1"
                date_start = cursor.execute(query, (id,)).fetchone()[0]
                date_start = datetime.strptime(date_start, "%Y-%m-%d").date()
                
                days_duration = duration.get(member["duration_service"], relativedelta(days=member["duration_service"]))
                date_end = date_start + days_duration
                    
                query = """ UPDATE membership SET service_id = ?, date_end = ? WHERE id = (
                    SELECT id FROM membership WHERE member_id = ? ORDER BY id DESC LIMIT 1) """
                cursor.execute(query, (member["service_id"], date_end, id))
            
            query = """ UPDATE members SET name = ?, lastname = ? WHERE id = ? """
            cursor.execute(query, (member["name"], member["lastname"], id))
            
            conn.commit()
            return get_last_member(id)
    except Exception as e:
        print(f"Error al editar miembro: {e}")
        conn.rollback()
        return None