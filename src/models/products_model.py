import sqlite3
from models.database import get_connection
from models.product import Product
from models.service import Service

def get_all_products_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM products """
        cursor.execute(query, )
        rows = cursor.fetchall()
        return [Product.from_row(row) for row in rows]
    
def get_all_services_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM services"""
        cursor.execute(query, )
        rows = cursor.fetchall()
        return [Service.from_row(row) for row in rows]
    
def get_last_product_from_db(cursor, product_id):
    query = """ SELECT * FROM products WHERE id = ?"""
    cursor.execute(query, (product_id,))
    row = cursor.fetchone()
    return Product.from_row(row) if row else None
    
def register_product_from_db(product):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ INSERT INTO products (name, price, stock) VALUES (?, ?, ?) """
            cursor.execute(query, (product["name"], product["price"], product["quantity"]))
            product_id = cursor.lastrowid
            
            new_product = get_last_product_from_db(cursor, product_id)
            
            conn.commit()
            return new_product
        except sqlite3.IntegrityError:
            conn.rollback()
            raise ValueError("Ya existe otro producto registrado con ese nombre")
        except Exception:
            conn.rollback()
            raise

def edit_product_from_db(product):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ UPDATE products SET name = ?, price = ?, stock = ? WHERE id = ? """
            cursor.execute(query, (product["name"], product["price"] , product["quantity"], product["id"]))
            
            updated_product = get_last_product_from_db(cursor, product["id"])
            
            conn.commit()
            return updated_product
        except sqlite3.IntegrityError:
            conn.rollback()
            raise ValueError("Ya existe otro producto registrado con ese nombre")
        except Exception:
            conn.rollback()
            raise

def get_last_service_from_db(cursor, service_id):
    query = """ SELECT * FROM services WHERE id = ?"""
    cursor.execute(query, (service_id,))
    row = cursor.fetchone()
    return Service.from_row(row) if row else None

def register_service_from_db(service):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ INSERT INTO services (name, price, duration) VALUES (?, ?, ?) """
            cursor.execute(query, (service["name"], service["price"], service["quantity"]))
            service_id = cursor.lastrowid
            
            new_service = get_last_service_from_db(cursor, service_id)
            
            conn.commit()
            return new_service
        except sqlite3.IntegrityError:
            conn.rollback()
            raise ValueError("Ya existe un servicio registrado con ese nombre.")
        except Exception:
            conn.rollback()
            raise

def edit_service_from_db(service):
    with get_connection() as conn:
        try:
            cursor = conn.cursor()
            query = """ UPDATE services SET name = ?, price = ?, duration = ? WHERE id = ? """
            cursor.execute(query, (service["name"], service["price"] , service["quantity"], service["id"]))
            
            updated__service = get_last_service_from_db(cursor, service["id"])
            
            conn.commit()
            return updated__service
        except sqlite3.IntegrityError:
            conn.rollback()
            raise ValueError("Ya existe otro servicio registrado con ese nombre.")
        except Exception:
            conn.rollback()
            raise
    
def update_product_status_from_db(product_id, new_status):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE products SET is_active = ? WHERE id = ? """
        cursor.execute(query, (new_status, product_id))
        conn.commit()
        return True

def update_service_status_from_db(service_id, new_status):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE services SET is_active = ? WHERE id = ? """
        cursor.execute(query, (new_status, service_id))
        conn.commit()
        return True

def get_row_index_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT COUNT(*) FROM products """
        cursor.execute(query, )
        row = cursor.fetchone()
        return row[0]