from services.inventory_managment import InventoryManager
from storage.JSON_storage import JSONStorage


def main():
    inventory = InventoryManager(JSONStorage())

    while True:
        print("\n===== INVENTORY MANAGER =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Restock Product")
        print("5. Record Sale")
        print("6. Calculate Inventory Value")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        try:
            if choice == 1:
                code = input("Product code: ").strip()
                name = input("Product name: ").strip()
                category = input("Category: ").strip()
                price = float(input("Price: "))
                quantity = int(input("Starting quantity: "))
                inventory.add_product(code, name, category, price, quantity)
                print(f"Product {name} added successfully.")
            elif choice == 2:
                products = inventory.view_products()
                if not products:
                    print("There are no products in inventory.")
                for product in products:
                    print(product)
            elif choice == 3:
                code = input("Product code to search: ").strip()
                product = inventory.search_product(code)
                print(product if product else "Product not found.")
            elif choice == 4:
                code = input("Product code to restock: ").strip()
                amount = int(input("Quantity to add: "))
                inventory.receive_stock(code, amount)
                print("Stock updated successfully.")
            elif choice == 5:
                code = input("Product code to sell: ").strip()
                amount = int(input("Quantity to sell: "))
                inventory.record_sale(code, amount)
                print("Sale recorded successfully.")
            elif choice == 6:
                total = inventory.calculate_total_inventory_value()
                print(f"Total inventory value: ${total:.2f}")
            elif choice == 7:
                print("Exiting program...")
                break
            else:
                print("Invalid choice. Please try again.")
        except (ValueError, LookupError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
