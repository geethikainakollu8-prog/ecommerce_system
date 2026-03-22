from models.product import Product
from models.customer import Customer
from models.order import Order

class EcommerceService:

    @staticmethod
    def add_product():
        name = input("Product Name: ")
        price = float(input("Price: "))
        stock = int(input("Stock: "))
        Product.add_product(name, price, stock)
        print("✅ Product Added")

    @staticmethod
    def add_customer():
        name = input("Customer Name: ")
        email = input("Email: ")
        Customer.add_customer(name, email)
        print("✅ Customer Added")

    @staticmethod
    def place_order():
        customer_id = int(input("Customer ID: "))
        product_id = int(input("Product ID: "))
        quantity = int(input("Quantity: "))

        Order.place_order(customer_id, product_id, quantity)
        Product.update_stock(product_id, quantity)

        print("🛒 Order Placed Successfully")

    @staticmethod
    def view_orders():
        orders = Order.get_orders()
        print("\n📦 Orders:")
        for o in orders:
            print(f"OrderID:{o[0]} | Customer:{o[1]} | Product:{o[2]} | Qty:{o[3]} | Total:{o[4]}")