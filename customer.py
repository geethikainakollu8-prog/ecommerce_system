from config.db_config import get_connection

class Customer:

    @staticmethod
    def add_customer(name, email):
        conn = get_connection()
        cursor = conn.cursor()

        query = "INSERT INTO customers (name, email) VALUES (%s, %s)"
        cursor.execute(query, (name, email))

        conn.commit()
        conn.close()

        print("✅ Customer added successfully")

    @staticmethod
    def get_customers():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM customers")
        data = cursor.fetchall()

        conn.close()
        return data