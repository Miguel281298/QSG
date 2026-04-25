from models.database import get_connection
from models.product import Product
from models.member import Member

from datetime import date
from dateutil.relativedelta import relativedelta

def get_member_by_id(member_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = """SELECT * FROM members WHERE id = ? """
        cursor.execute(query, (member_id,))
        row = cursor.fetchone()
        return Member.from_row(row) if row else None
    finally:
        conn.close()

def get_all_products():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(""" SELECT * FROM products """)
        rows = cursor.fetchall()
        return [Product.from_row(row) for row in rows]
    finally:
        conn.close()
        
def get_member_info(member_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = """ SELECT m.name, m.lastname, s.name, s.price
        FROM members  as m
        JOIN membership as ms ON m.id = ms.member_id  
        JOIN services as s ON ms.service_id = s.id
        WHERE ms.member_id = ? 
        order by ms.id DESC 
        LIMIT 1 """
        cursor.execute(query, (member_id,))
        row = cursor.fetchone()
        
        return  {
            "name": row[0],
            "lastname": row[1],
            "service": row[2],
            "price": row[3]
        } if row else None
    finally:
        conn.close()

def insert_membership_payment(member_id, service_id):
    conn = get_connection()
    try:
        date_today = date.today()
        date_end = date_today + relativedelta(months=1)
        cursor = conn.cursor()

        query = """ INSERT INTO membership (member_id, service_id, date, date_end) VALUES (?, ?, ?, ?) """
        cursor.execute(query, (member_id, service_id, date_today, date_end))

        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def insert_product_sale(product_id, quantity):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        
        query = """ INSERT INTO sales (product_id, quantity, date) 
                VALUES (?, ?, date('now')) """
        cursor.execute(query, (product_id, quantity))
        
        query = """ UPDATE products SET stock = stock + ? WHERE id = ? """
        cursor.execute(query, (quantity, product_id))

        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()