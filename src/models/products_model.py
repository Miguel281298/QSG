from models.database import get_connection
from models.product import Product

def get_all_products():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            query = """ SELECT * FROM products """
            cursor.execute(query, )
            rows = cursor.fetchall()
            return [Product.from_row(row) for row in rows]
    except Exception as e:
        print(f"Error al obtener productos: {e}")
        return None
    
def register_product(product):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            query = """ INSERT INTO products (name, price, stock) VALUES (?, ?, ?) """
            cursor.execute(query, (product["name"], product["price"], product["stock"]))
            product_id = cursor.lastrowid
            return product_id
    except Exception as e:
        print(f"Error al registrar producto: {e}")
        conn.rollback()
        return None
        
def get_last_product(product_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            query = """ SELECT * FROM products WHERE id = ?"""
            cursor.execute(query, (product_id,))
            row = cursor.fetchone()
            return Product.from_row(row) if row else []
    except Exception as e:
        print(f"Error al obtener producto: {e}")
        return None
    
def edit_product(id, product):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            query = """ UPDATE products SET name = ?, price = ?, stock = ? WHERE id = ? """
            cursor.execute(query, (product["name"], product["price"] , product["stock"], id))
            
            conn.commit()
            return get_last_product(id)
    except Exception as e:
        print(f"Error al editar producto: {e}")
        conn.rollback()
        return None
    
def update_product_status(product_id, new_status):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            query = """ UPDATE products SET is_active = ? WHERE id = ? """
            cursor.execute(query, (new_status, product_id))
            
            conn.commit()
            return True
    except Exception as e:
        print(f"Error al actualizar producto: {e}")