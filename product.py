from config.db_config import get_connection

class Product:

    @staticmethod
    def add_product(name, price, stock):
        conn = get_connection()
        cursor = conn.cursor()

        query = "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, price, stock))

        conn.commit()
        conn.close()

        print("✅ Product added successfully")

    @staticmethod
    def get_products():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        data = cursor.fetchall()

        conn.close()
        return data
    
    @staticmethod
    def update_stock(product_id, quantity):
        conn = get_connection()
        cursor = conn.cursor()
        query = "UPDATE products SET stock = stock - %s WHERE id=%s"
        cursor.execute(query, (quantity, product_id))
        conn.commit()
        conn.close()