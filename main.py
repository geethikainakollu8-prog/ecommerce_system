from services.ecommerce_service import EcommerceService

def menu():
    while True:
        print("\n===== E-Commerce System =====")
        print("1. Add Product")
        print("2. Add Customer")
        print("3. Place Order")
        print("4. View Orders")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            EcommerceService.add_product()
        elif choice == '2':
            EcommerceService.add_customer()
        elif choice == '3':
            EcommerceService.place_order()
        elif choice == '4':
            EcommerceService.view_orders()
        elif choice == '5':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()