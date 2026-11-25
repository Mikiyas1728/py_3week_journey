# list products
products = ["Laptop", "Mouse", "Keyboard","Scanner","Camera"]
print("Available Products: ")
for product in products:
    print(product)
print()
print(f"First Product: {products[0]}")
print(f"Last Product: {products[-1]}")
print(f"Number of Product: {len(products)}")
print()

#product management
products.append("Printer")
products.insert(1,"Headphones")
products[2] = "Wireless-Mouse"
products.remove("Keyboard")
for product in products:
    print(product)
print()

# match products list with its quantity in stock
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
stock_quantities = [10, 25, 15, 30]
total_stock_quantity = 0
for product in range(len(products)):
    print(
        f"Product name: {products[product]}",
        f"\nStock Quantity: {stock_quantities[product]}")
    total_stock_quantity += stock_quantities[product]
print(f"Total Inventory: {total_stock_quantity}")
print()

# sorting and reversing eg
product_prices = [1500, 500, 3500, 2000, 1000]
print(f"Original prices: {product_prices}")

product_prices.sort()
print(f"Ascending order prices: {product_prices}")

product_prices.reverse()
print(f"Descending order prices: {product_prices}")

print(f"Total Number of prices: {len(product_prices)}")
print()


products = ["Laptop", "Mouse", "Keyboard"]
product_categories = ("Electronics", "Furniture", "Clothing")
product_prices = [15000, 500, 3500]

print("=== Available products ===")
for product in products:
    print(product)
products.append("Monitor")
product_prices.append(5000)
products[1] = "Wireless mouse"
products.remove("Keyboard")
product_prices.pop(2)
print(products)
print("=== Product Catagories ===")
for category in product_categories:
    print(category)
print(f"=== Total Products: {len(products)} ===")
total_inventory_value = 0
for product in range(len(products)):
    total_inventory_value += product_prices[product]
print(f"Total inventory Value: ETB{total_inventory_value:,.2f}")