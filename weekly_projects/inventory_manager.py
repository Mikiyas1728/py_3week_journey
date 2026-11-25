inventory = []


def add_product():
    product_code = input("Enter the product code: ")
    for product in inventory:
        if product_code == product['code']:
            print("\nERROR..Duplicate product code")
            return
        
    product_name = input("Enter the product name: ")
    product_price = float(input("Enter the product price: "))
    product_quantity = int(input("Enter the product quantity: "))
    if product_price >= 0 and product_quantity >=0:
            inventory.append({
                'name' : product_name,
                'code' : product_code,
                'price' : product_price,
                'quantity' : product_quantity
                })
    print("\nProduct added succesfully")
    

def view_products():
    if len(inventory) > 0:
        for product in inventory:
            print("========= PRODUCT ==========")
            print(f"Product code: {product['code']}")
            print(f"Product name: {product['name']}")
            print(f"Product Price: {product['price']:,.2f}")
            print(f"Product Quantity: {product['quantity']}")
            print("==============================")
    else:
        print("Inventory is currently empty.")

def search_product():
    search_code = input("Enter a product code to search: ")
    for product in inventory:
        if search_code == product['code']:
            print(f"\nProduct found.....")
            print(f"Name: {product['name']}")
            print(f"Price: {product['price']}")
            print(f"Quantity: {product['quantity']}")
            break
    else:
        print("\nProduct not available")


def restock_product():
    product_code = input("Enter a product code to restock: ")
    for product in inventory:
        if product_code == product['code']:
            new_units = int(input("Enter how many units was received: "))
            if new_units >= 0:
                product['quantity'] += new_units
                print("\nRestock Succesfull...")
                print(f"Current quantity: {product['quantity']}")
                break
            
    else:
        print("\nProduct code not recognised for restock, New products need to be added first")


def record_sale():
    product_code = input("Enter a product code to record a sale: ")
    for product in inventory:
            if product_code == product['code']:
                quantity_sold = int(input("Enter amount of quantity sold: "))
                if quantity_sold > product['quantity']:
                    print("\nInsufficent Stock!!!")
                    break
                elif quantity_sold > 0 and quantity_sold <= product['quantity']:
                    product['quantity'] -= quantity_sold
                    print("\nSales recorded")
                    break
                else:
                    print("\nInvalid sales amount!!!")
                    break
    else:
        print("\nProduct code not recognised for sale, New products need to be added first")     


def calculate_inventory_value():
    total_value = 0
    for products in inventory:
        total_value += (products['price'] * products['quantity'])
    print(f"\nTotal Inventory Value: ETB {total_value:,.2f}")



def view_low_stock():
    min_stock = 5
    print("\n====== Low - Stock Products ======")
    for product in inventory:
        if product['quantity'] <= min_stock:
            print(f"Product name: {product['name']}")


def total_inventory_status():
    total_products = len(inventory)
    total_units = 0
    for product in inventory:
        total_units += product['quantity']

    print(f"Total number of products in inventory: {total_products}")
    print(f"Total number of units in inventory: {total_units}")

def main():
    while True:
        print("\n===== INVENTORY MANAGER =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Restock Product")
        print("5. Record Sale")
        print("6. Calculate Inventory Value")
        print("7. View Low Stock")
        print("8. View Inventory Status")
        print("9. Exit.")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_product()
        elif choice == 2:
            view_products()
        elif choice == 3:
            search_product()
        elif choice == 4:
            restock_product()
        elif choice == 5:
            record_sale()
        elif choice == 6:
            calculate_inventory_value()
        elif choice == 7:
            view_low_stock()
        elif choice == 8:
            total_inventory_status()
        elif choice == 9:
            print("Exiting program...")
            break
        else:
            print("Invalid option!!!")


main()