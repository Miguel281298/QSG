from models.database import get_connection
from models.product import Product

def get_all_products_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM products """
        cursor.execute(query, )
        rows = cursor.fetchall()
        return [Product.from_row(row) for row in rows]
    
def register_product_from_db(product):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ INSERT INTO products (name, price, stock) VALUES (?, ?, ?) """
        cursor.execute(query, (product["name"], product["price"], product["stock"]))
        product_id = cursor.lastrowid
        conn.commit()
        return product_id
    
def get_last_product_from_db(product_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM products WHERE id = ?"""
        cursor.execute(query, (product_id,))
        row = cursor.fetchone()
        return Product.from_row(row) if row else None
    
def edit_product_from_db(product):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE products SET name = ?, price = ?, stock = ? WHERE id = ? """
        cursor.execute(query, (product["name"], product["price"] , product["stock"], product["id"]))
        conn.commit()
    return get_last_product_from_db(product["id"])
    
def update_product_status_from_db(product_id, new_status):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE products SET is_active = ? WHERE id = ? """
        cursor.execute(query, (new_status, product_id))
        conn.commit()
        return True