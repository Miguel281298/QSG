from models.database import get_connection
from models.product import Product
from models.member import Member
from models.sale import Sale

from datetime import date
from dateutil.relativedelta import relativedelta

def get_member_by_id(member_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """SELECT * FROM members WHERE id = ? """
            cursor.execute(query, (member_id,))
            row = cursor.fetchone()
            return Member.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener miembro: {e}")
        return None

def get_all_products():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(""" SELECT * FROM products WHERE is_active = 1 ORDER BY is_service DESC, name ASC """)
            rows = cursor.fetchall()
            return [Product.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener los productos: {e}")
        return None
        
def get_member_info(member_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ SELECT m.name, m.lastname, s.name As service, s.price
            FROM members  as m
            JOIN membership as ms ON m.id = ms.member_id  
            JOIN services as s ON ms.service_id = s.id
            WHERE ms.member_id = ? 
            ORDER BY ms.id DESC 
            LIMIT 1 """
            cursor.execute(query, (member_id,))
            row = cursor.fetchone()
            return Member.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener miembro: {e}")
        return None

def insert_membership_payment(member_id, service_name):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ SELECT id, price, duration FROM services WHERE name = ? """
            cursor.execute(query, (service_name,))
            result = cursor.fetchone()
            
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
            detail_sale_id = cursor.lastrowid
            
            query = """ INSERT INTO membership (member_id, service_id, detail_sale_id, date_start, date_end) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (member_id, service_id, detail_sale_id, date_today, date_end))

            conn.commit()
            return sale_id
    except Exception as e:
        print(f"Error al registrar miembresia: {e}")
        conn.rollback()
        return None

def insert_product_sale(product_id, quantity):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ SELECT price FROM products WHERE id = ? """
            cursor.execute(query, (product_id,))
            result = cursor.fetchone()
            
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
            return sale_id
    except Exception as e:
        print(f"Error al registrar venta: {e}")
        conn.rollback()
        return None
        
def get_all_sales():
    try: 
        with get_connection() as conn:
            date_today = date.today()
            cursor = conn.cursor()
            query = """ SELECT COALESCE(p.name, s.name) AS concept, 
                ds.quantity, 
                ds.price, 
                ds.subtotal
            FROM sales 
            JOIN details_sale ds ON sales.id = ds.sale_id
            LEFT JOIN products p ON ds.product_id = p.id
            LEFT JOIN services s ON ds.service_id = s.id
            WHERE sales.date = ?
            ORDER BY ds.id DESC """
            cursor.execute(query, (date_today,))
            rows = cursor.fetchall()
            
            return [Sale.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener las ventas: {e}")
        conn.rollback()
        return None
        
def get_last_sale(sale_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ SELECT COALESCE(p.name, s.name) AS concept, 
                ds.quantity, 
                ds.price, 
                ds.subtotal
            FROM sales 
            JOIN details_sale ds ON sales.id = ds.sale_id
            LEFT JOIN products p ON ds.product_id = p.id
            LEFT JOIN services s ON ds.service_id = s.id
            WHERE sales.id = ? """
            cursor.execute(query, (sale_id,))
            row = cursor.fetchone()
            
            return Sale.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener venta: {e}")
        conn.rollback()
        return None