from inventory.storage import load_products, save_products
from inventory.operations import (
    add_product,
    view_product,
    search_product,
    receive_stock,
    record_sale,
    calculate_inventory_value
)
products = load_products()
def main():
    while True:
        print("\n===== INVENTORY MANAGER =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Restock Product")
        print("5. Record Sale")
        print("6. Calculate Inventory Value")
        print("7. Exit.")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            add_product(products)
        elif choice == 2:
            view_product(products)
        elif choice == 3:
            search_product(products)
        elif choice == 4:
            receive_stock(products)
        elif choice == 5:
            record_sale(products)
        elif choice == 6:
            calculate_inventory_value(products)
        elif choice == 7:
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    main()