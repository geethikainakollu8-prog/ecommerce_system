import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ongole@123",       # 🔴 change if needed
        database="ecommerce_db"   # 🔴 your DB name
    )