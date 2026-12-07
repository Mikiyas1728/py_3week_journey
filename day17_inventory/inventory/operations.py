from inventory.storage import load_products, save_products
def add_product(products):
    try:
        product_code = input("Enter the product code: ")
        for product in products:
            if product_code == product['code']:
                print("\nERROR..Duplicate product code")
                return
            
        product_name = input("Enter the product name: ")
        if not product_name:
            raise ValueError("Product name can not be empty!!")
        product_price = float(input("Enter the product price: "))
        product_quantity = int(input("Enter the product quantity: "))
        if product_price > 0 and product_quantity >=0:
                products.append({
                    'name' : product_name,
                    'code' : product_code,
                    'price' : product_price,
                    'quantity' : product_quantity
                    })
                save_products(products)    
                print("\nProduct added succesfully")
    except (ValueError, TypeError) as e:
        print(f"Invalid input: {e}. Please enter valid data types for price and quantity.")
    
def view_product(products):
    for product in products:
        for key,value in product.items():
            print(f"{key}: {value}")
        print("-----------------")


def search_product(products):
    search_code = input("Enter a product code to search: ")
    for product in products:
        if search_code == product['code']:
            print(f"\nProduct found.....")
            print(f"Name: {product['name']}")
            print(f"Price: {product['price']}")
            print(f"Quantity: {product['quantity']}")
            break
    else:
        print("\nProduct not available")

def receive_stock(products):
    try:
        product_code = input("Enter a product code to restock: ")
    except ValueError as e:
        print(f"Invalid input: {e}. Please enter a valid product code.")
        return
    for product in products:
        if product_code == product['code']:
            try:
                new_units = int(input("Enter how many units was received: "))
            except ValueError as e:
                print(f"Invalid input: {e}. Please enter a valid number of units.")
                return
            if new_units > 0:
                product['quantity'] += new_units
                print("\nRestock Succesfull...")
                print(f"Current quantity: {product['quantity']}")
                save_products(products)
                break
            
    else:
        print("\nProduct code not recognised for restock, New products need to be added first")

def record_sale(products):
    try:
        product_code = input("Enter a product code to record a sale: ")
    except ValueError as e:
        print(f"Invalid input: {e}. Please enter a valid product code.")
    for product in products:
            if product_code == product['code']:
                try:
                    quantity_sold = int(input("Enter amount of quantity sold: "))
                except ValueError as e:
                    print(f"Invalid input: {e}. Please enter a valid number for quantity sold.")
                    return
                if quantity_sold > product['quantity']:
                    print("\nInsufficent Stock!!!")
                    break
                elif quantity_sold > 0 and quantity_sold <= product['quantity']:
                    product['quantity'] -= quantity_sold
                    save_products(products)
                    print("\nSales recorded")
                    break
                else:
                    print("\nInvalid sales amount!!!")
                    break
    else:
        print("\nProduct code not recognised for sale, New products need to be added first")

def calculate_inventory_value(products):
    total_value = 0
    for product in products:
        total_value += (product['price'] * product['quantity'])
    print(f"\nTotal Inventory Value: ETB {total_value:,.2f}")
