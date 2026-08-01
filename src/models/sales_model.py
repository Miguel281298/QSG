from models.database import get_connection
from models.product import Product
from models.member import Member
from models.sale import Sale

import time
from datetime import datetime, date
from dateutil.relativedelta import relativedelta

duration = {
    30: relativedelta(months=1),
    31: relativedelta(months=1),
    14: relativedelta(weeks=2),
    15: relativedelta(weeks=2),
    7:  relativedelta(days=7),
    8:  relativedelta(days=7)
}

def get_member_by_id(member_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """SELECT * FROM members WHERE id = ? """
        cursor.execute(query, (member_id,))
        row = cursor.fetchone()
        return Member.from_row(row) if row else None

def get_all_products_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM products WHERE is_active = 1 ORDER BY is_service DESC, LOWER(name) ASC """
        cursor.execute(query)
        rows = cursor.fetchall()
        return [Product.from_row(row) for row in rows]
        
def get_member_info_from_db(member_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT m.name, m.lastname, s.name As service, s.price, s.is_active As service_active
        FROM members  as m
        JOIN membership as ms ON m.id = ms.member_id  
        JOIN services as s ON ms.service_id = s.id
        WHERE ms.member_id = ? 
        ORDER BY ms.id DESC 
        LIMIT 1 """
        cursor.execute(query, (member_id,))
        row = cursor.fetchone()
        return Member.from_row(row) if row else None

def insert_membership_payment_from_db(member_id, service_name, days_remaining=0):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ SELECT id, price, duration FROM services WHERE name = ? """
            cursor.execute(query, (service_name,))
            result = cursor.fetchone()
            
            service_id, price, days_duration = result
            
            sale_id = insert_sale_from_db(cursor, price)
            
            date_start = date.today() + relativedelta(days=days_remaining)
            days_duration = duration.get(days_duration, relativedelta(days=days_duration))
            date_end = date_start + days_duration
            
            query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (sale_id, service_id, 1, price, price))
            detail_sale_id = cursor.lastrowid
            
            query = """ INSERT INTO membership (member_id, service_id, detail_sale_id, date_start, date_end) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (member_id, service_id, detail_sale_id, date_start, date_end))

            conn.commit()
            return sale_id
        except Exception:
            conn.rollback()
            raise

def insert_product_sale_from_db(product_id, quantity):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ SELECT price FROM products WHERE id = ? """
            cursor.execute(query, (product_id,))
            result = cursor.fetchone()
            
            price = result[0]
            total = price * quantity
            
            sale_id = insert_sale_from_db(cursor, total)
            
            query = """ INSERT INTO details_sale (sale_id, product_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
            cursor.execute(query, (sale_id, product_id, quantity, price, total))
            
            if product_id != 1:
                query = """ UPDATE products SET stock = stock - ? WHERE id = ? """
                cursor.execute(query, (quantity, product_id))
            conn.commit()
            return sale_id
        except Exception:
            conn.rollback()
            raise
        
def get_all_sales_from_db():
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
        
def get_last_sale_from_db(sale_id):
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
        
        return Sale.from_row(row) if row else None
    
def get_sales_from_db(params, type_sale):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT COALESCE(p.name, s.name) AS concept, 
            ds.quantity, 
            ds.price, 
            ds.subtotal,
            sales.date,
            sales.hour,
            COALESCE(p.is_service, s.is_service) AS type_sale
        FROM sales 
        JOIN details_sale ds ON sales.id = ds.sale_id
        LEFT JOIN products p ON ds.product_id = p.id
        LEFT JOIN services s ON ds.service_id = s.id
        WHERE sales.date BETWEEN ? AND ? """
        
        if type_sale != 2:
            query += " AND type_sale = ? "
            params.append(type_sale)
        
        cursor.execute(query, (params))
        rows = cursor.fetchall()
        
        return [Sale.from_row(row) for row in rows]
    
def insert_sale_from_db(cursor, total):
    now = datetime.now()
    date_today = now.date()
    hour = time.strftime("%I:%M")
    period = "AM" if now.hour < 12 else "PM"
    hour = f"{hour} {period}"
    query = """ INSERT INTO sales (date, hour, total) VALUES (?, ?, ?) """
    cursor.execute(query, (date_today, hour, total))
    sale_id = cursor.lastrowid
    return sale_id

def insert_cart_sale_from_db(cursor, sale_id, item):
    if item["type"] == "membership":
        query = """ SELECT id, duration FROM services WHERE name = ? """
        cursor.execute(query, (item["service_name"],))
        result = cursor.fetchone()
        service_id, days_duration = result
        
        query = """ INSERT INTO details_sale (sale_id, service_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
        cursor.execute(query, (sale_id, service_id, 1, item["price"], item["subtotal"]))
        detail_sale_id = cursor.lastrowid
        
        date_start = date.today() + relativedelta(days=item["days_remaining"])
        days_duration = duration.get(days_duration, relativedelta(days=days_duration))
        date_end = date_start + days_duration
        
        query = """ INSERT INTO membership (member_id, service_id, detail_sale_id, date_start, date_end) VALUES (?, ?, ?, ?, ?) """
        cursor.execute(query, (item["member_id"], service_id, detail_sale_id, date_start, date_end))
    
    elif item["type"] == "product":
        query = """ INSERT INTO details_sale (sale_id, product_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?) """
        cursor.execute(query, (sale_id, item["product_id"], item["quantity"], item["price"], item["subtotal"]))
        
        if item["product_id"] != 1:
            query = """ UPDATE products SET stock = stock - ? WHERE id = ? """
            cursor.execute(query, (item["quantity"], item["product_id"]))