from models.database import get_connection
from models.product import Product
from models.member import Member
from models.sale import Sale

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

def insert_membership_payment(member_id, service_name):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = """ SELECT id, price, duration FROM services WHERE name = ? """
        cursor.execute(query, (service_name,))
        result = cursor.fetchone()
        
        if not result:
            return False
        
        service_id, price, duration = result
        date_today = date.today()
        
        if duration == 30:
            date_end = date_today + relativedelta(months=1)
        elif duration == 7:
            date_end = date_today + relativedelta(days=7)
                
        query = """ INSERT INTO sales (date, total) VALUES (?, ?) """
        cursor.execute(query, (date_today, price))
        
        sale_id = cursor.lastrowid
        
        query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
        cursor.execute(query, (sale_id, service_id, 1, price, price))
        
        query = """ INSERT INTO membership (member_id, service_id, date_start, date_end) VALUES (?, ?, ?, ?) """
        cursor.execute(query, (member_id, service_id, date_today, date_end))

        conn.commit()
        return True
    except Exception as e:
        print(f"Error en la transacción: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def insert_product_sale(product_id, quantity):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = """ SELECT price FROM products WHERE id = ? """
        cursor.execute(query, (product_id,))
        result = cursor.fetchone()
        
        if not result:
            return False
        
        price = result[0]
        total = price * quantity
        date_today = date.today()
                
        query = """ INSERT INTO sales (date, total) VALUES (?, ?) """
        cursor.execute(query, (date_today, total))
        
        sale_id = cursor.lastrowid
        
        query = """ INSERT INTO details_sale (sale_id, product_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
        cursor.execute(query, (sale_id, product_id, quantity, price, total))
        
        if product_id != 1:
            query = """ UPDATE products SET stock = stock - ? WHERE id = ? """
            cursor.execute(query, (quantity, product_id))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error en la transacción: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()
        
def get_all_sales():
    conn = get_connection()
    try: 
        date_today = date.today()
        cursor = conn.cursor()
        query = """ SELECT  COALESCE(p.name, s.name) AS concept, 
            ds.quantity, 
            ds.price, 
            (ds.quantity * ds.price) AS subtotal,
            sales.date
        FROM sales 
        JOIN details_sale ds ON sales.id = ds.sale_id
        LEFT JOIN products p ON ds.product_id = p.id
        LEFT JOIN services s ON ds.service_id = s.id
        WHERE sales.date = ?
        ORDER BY ds.id DESC """
        cursor.execute(query, (date_today,))
        rows = cursor.fetchone()
        
        return [Sale.from_row(row) for row in rows] if rows else None
    except Exception as e:
        print(f"Error en la transacción: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()
        
def get_last_membership():
    conn = get_connection()
    try:
        date_today = date.today()
        cursor = conn.cursor()
        query = """ SELECT s.name, ds.quantity, ds.price, ds.subtotal
		FROM sales
		JOIN details_sale as ds ON sales.id = ds.sale_id
        JOIN services as s ON ds.service_id = s.id
        WHERE sales.date = ?
        ORDER BY ds.id DESC 
        LIMIT 1 """
        cursor.execute(query, (date_today,))
        row = cursor.fetchone()
        
        return Sale.from_row(row) if row else None
    except Exception as e:
        print(f"Error en la transacción: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()
        
def get_last_product():
    conn = get_connection()
    try:
        date_today = date.today()
        cursor = conn.cursor()
        query = """ SELECT p.name, ds.quantity, ds.price, ds.subtotal
        FROM sales
		JOIN details_sale as ds ON sales.id = ds.sale_id
        JOIN products as p ON ds.product_id = p.id
        WHERE sales.date = ?
		ORDER by ds.id DESC
		LIMIT 1 """
        cursor.execute(query, (date_today,))
        row = cursor.fetchone()
        
        return Sale.from_row(row) if row else None
    except Exception as e:
        print(f"Error en la transacción: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()