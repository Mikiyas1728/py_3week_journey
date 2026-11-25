# function examples

def display_product(name,code,price,quantity):
    print(f"Product Name: {name}")
    print(f"Product Code: {code}")
    print(f"Product Price: {price:,.2f}")
    print(f"Product Quantity: {quantity}")
    print("=========================")

def calculate_inventory_value(price,quantity):
    return price * quantity

products_list1 = [
    {
        "name" : "Laptop",
        "code" : "PRO001",
        "price" : 45000,
        "quantity" : 10
    },
    {
        "name" : "Mouse",
        "code" : "PRO002",
        "price" : 500,
        "quantity" : 20
    },
    {
        "name" : "Keyboard",
        "code" : "PRO003",
        "price" : 1500,    
        "quantity" : 15
    }
]

for product in products_list1:
    display_product(product["name"],product["code"],product["price"],product["quantity"])

total_inventory_value = 0
for product in products_list1:
    total_inventory_value += calculate_inventory_value(product["price"],product["quantity"])
print(f"Total Inventory Value: ETB{total_inventory_value:,.2f}")
print("=========================")
print()
products_list2 = [
    {
        "name" : "Laptop",
        "code" : "PRO001",
        "price" : 45000,
        "quantity" : 0
    },
    {
        "name" : "Mouse",
        "code" : "PRO002",
        "price" : 500,
        "quantity" : 3
    },
    {
        "name" : "Keyboard",
        "code" : "PRO003",
        "price" : 1500,    
        "quantity" : 5
    }
]
products_list2.append({
        "name" : "Monitor",
        "code" : "PRO004",
        "price" : 15000,    
        "quantity" : 20
    })

def check_stock(name,quantity,minimum_stock = 5):
    if quantity == 0:
        return name+": Out of stock!!"
    elif quantity > 0 and quantity < minimum_stock:
        return name+": Restock Required!"
    elif quantity >= minimum_stock:
        return name+": Stock Available.."
    else:
        return "Invalid option"


for product in products_list2:
    print(check_stock(product["name"],product["quantity"]))
print()
def calculate_discount(price,discount_percentage):
    discount_amount = price * (discount_percentage)/100
    final_price = price - discount_amount
    return final_price


print(f"Final Price: ETB{calculate_discount(45000,10):,.2f}")
print(f"Final Price: ETB{calculate_discount(500,5):,.2f}")
print(f"Final Price: ETB{calculate_discount(1500,15):,.2f}")
print()
products = [
    {
        "code": "PRD001",
        "name": "Console",
        "price": 25000,
        "quantity": 10
    },
    {
        "code": "PRD002",
        "name": "Camera",
        "price": 50000,
        "quantity": 20
    },
    {
        "code": "PRD003",
        "name": "Scanner",
        "price": 5500,
        "quantity": 15
    }
]


def display_inventory_report(products):
    total_inventory_value = 0
    print("=========================")
    for product in products:
        display_product(product["name"],product["code"],product["price"],product["quantity"])
        print(f"Inventory value for {product["name"]}: ETB {calculate_inventory_value(product["price"],product["quantity"]):,.2f}")
        print("=========================")
        total_inventory_value += calculate_inventory_value(product["price"],product["quantity"])
    print(f"Total Inventory Value: ETB{total_inventory_value:,.2f}")
    print("=========================")

display_inventory_report(products)