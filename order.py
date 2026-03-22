from config.db_config import get_connection

class Order:

    @staticmethod
    def place_order(customer_id, product_id, quantity):
        conn = get_connection()
        cursor = conn.cursor()

        # Get product price
        cursor.execute("SELECT price FROM products WHERE id=%s", (product_id,))
        price = cursor.fetchone()[0]

        total_price = price * quantity

        # Insert order
        query = """INSERT INTO orders (customer_id, product_id, quantity, total_price)
                   VALUES (%s, %s, %s, %s)"""
        cursor.execute(query, (customer_id, product_id, quantity, total_price))

        conn.commit()
        conn.close()

    @staticmethod
    def get_orders():
        conn = get_connection()
        cursor = conn.cursor()
        query = """
        SELECT o.id, c.name, p.name, o.quantity, o.total_price
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        JOIN products p ON o.product_id = p.id
        """
        cursor.execute(query)
        data = cursor.fetchall()
        conn.close()
        return data