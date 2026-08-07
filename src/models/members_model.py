from models.database import get_connection
from models.member import Member
from models.service import Service

import time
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

def get_all_services_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM services WHERE is_active = 1")
        rows = cursor.fetchall()
        return [Service.from_row(row) for row in rows]
        
def get_all_members_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        date_today = date.today()
        
        query = """ SELECT m.id, m.name,  m.lastname,  s.name AS service,  ms.date_end,
            CASE 
                WHEN ms.date_end <= date(?) THEN 'Vencido'    
                WHEN CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) = 1 THEN '1 día'
                ELSE CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER) || ' días'
            END AS expiration,
            s.is_active AS service_active,
            m.is_active
        FROM members AS m
        JOIN membership AS ms ON m.id = ms.member_id
        JOIN services AS s ON ms.service_id = s.id
        WHERE ms.id = (
            SELECT MAX(ms2.id) 
            FROM membership AS ms2 
            WHERE ms2.member_id = m.id)
        ORDER BY m.id """
        cursor.execute(query, (date_today, date_today, date_today))
        rows = cursor.fetchall()
        return [Member.from_row(row) for row in rows]

def get_last_member(cursor, member_id):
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
    return Member.from_row(row) if row else None
    
def register_membership_from_db(member, editable, days_remaining=None):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            
            if not editable:
                query = """ INSERT INTO members (name, lastname) VALUES (?, ?) """
                cursor.execute(query, (member["name"], member["lastname"]))
                member["id"] = cursor.lastrowid
            else:
                query = """ UPDATE members SET name = ?, lastname = ? WHERE id = ? """
                cursor.execute(query, (member["name"], member["lastname"], member["id"]))
            
            date_start = date.today() + relativedelta(days = days_remaining)
            
            days_duration = duration.get(member["duration_service"], relativedelta(days=member["duration_service"]))
            date_end = date_start + days_duration
            
            now = datetime.now()
            hour = time.strftime("%I:%M")
            period = "AM" if now.hour < 12 else "PM"
            hour = f"{hour} {period}"
                
            query = """ INSERT INTO sales (date, hour, total) VALUES (?, ?, ?) """
            cursor.execute(query, (date.today(), hour, member["price_service"]))
            sale_id = cursor.lastrowid
            
            query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (sale_id, member["service_id"], 1, member["price_service"], member["price_service"]))
            detail_sale_id = cursor.lastrowid
            
            query = """ INSERT INTO membership (member_id, service_id, detail_sale_id, date_start, date_end) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (member["id"], member["service_id"], detail_sale_id, date_start, date_end))
            
            new_member = get_last_member(cursor, member["id"])
            
            conn.commit()
            return sale_id, new_member
        except Exception:
            conn.rollback()
            raise 
    
def edit_member_from_db(member, is_same_service):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            
            query = """ UPDATE members SET name = ?, lastname = ?, is_active = 1 WHERE id = ? """
            cursor.execute(query, (member["name"], member["lastname"], member["id"]))
            
            if not is_same_service:
                query = """ SELECT ms.id AS membership_id, ms.detail_sale_id, ds.sale_id, ms.date_start
                    FROM membership AS ms
                    JOIN details_sale AS ds ON ms.detail_sale_id = ds.id
                    WHERE ms.member_id = ?
                    ORDER BY ms.id DESC 
                    LIMIT 1 """
                cursor.execute(query, (member["id"],))
                result = cursor.fetchone()
                
                if not result:
                    return None
                
                membership_id = result["membership_id"]
                detail_sale_id = result["detail_sale_id"]
                sale_id = result["sale_id"]
                date_start = result["date_start"]
                
                date_start = datetime.strptime(date_start, "%Y-%m-%d").date()
                
                days_duration = duration.get(member["duration_service"], relativedelta(days=member["duration_service"]))
                date_end = date_start + days_duration
                
                query = """ UPDATE details_sale SET service_id = ?, price = ?, subtotal = ? WHERE id = ? """
                cursor.execute(query,(member["service_id"], member["price_service"], member["price_service"], detail_sale_id))
                
                query = """ UPDATE sales SET total = (SELECT SUM(subtotal) FROM details_sale WHERE sale_id = ?) WHERE id = ?"""
                cursor.execute(query, (sale_id, sale_id))
                
                query = """ UPDATE membership SET service_id = ?, date_end = ? WHERE id = ? """
                cursor.execute(query, (member["service_id"], date_end, membership_id))
            
            updated_member = get_last_member(cursor, member["id"])
            conn.commit()
            return updated_member
        except Exception:
            conn.rollback()
            raise
    
def get_remaining_days_from_db(member_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        date_today = date.today()
        
        query = """ SELECT 
                CASE 
                    WHEN ms.date_end <= date(?) THEN 0
                    ELSE CAST(julianday(ms.date_end) - julianday(date(?)) AS INTEGER)
                END AS remaining_days
            FROM membership AS ms
            WHERE ms.member_id = ?
            ORDER BY ms.id DESC
            LIMIT 1 """
        cursor.execute(query, (date_today, date_today, member_id))
        row = cursor.fetchone()
        
        return row[0] if row else 0

def update_member_status_from_db(member_id, new_status):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE members SET is_active = ? WHERE id = ? """
        cursor.execute(query, (new_status, member_id))
        conn.commit()
        return True