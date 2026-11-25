# store information
STORE_NAME = "Tech Store"
store_balance = 150000.75
total_products = 35
is_open = True
last_delivery = "2024-06-15"
STORE_CURRENCY = "ETB"

# Display store information
print("===== STORE INFORMATION =====")
print("Store Name:", STORE_NAME)
print("Store Balance:", STORE_CURRENCY, store_balance)
print("Total Products:", total_products)
print("Is Store Open?:", is_open)
print("Last Delivery Date:", last_delivery)

# Display variables and their types
print("\n===== VARIABLE TYPES =====")
print("STORE_NAME:", type(STORE_NAME))
print("store_balance:", type(store_balance))
print("total_products:", type(total_products))
print("is_open:", type(is_open))
print("last_delivery:", type(last_delivery))

# Product information
product_name = "Smartphone"
product_price = "25000.50"
product_quantity = "8"

# Type conversion
product_price = float(product_price)
product_quantity = int(product_quantity)

# Calculate total value of products
total_value = product_price * product_quantity

# Display product information
print("\n===== PRODUCT INFORMATION =====")
print("Product Name:", product_name)
print("Product Price:", STORE_CURRENCY, product_price)
print("Product Quantity:", product_quantity)
print("Total Value:", STORE_CURRENCY, total_value)

# Display variables and their types after type conversion
print("\n===== VARIABLE TYPES AFTER TYPE CONVERSION =====")
print("product_name:", type(product_name))
print("product_price:", type(product_price))
print("product_quantity:", type(product_quantity))
print("total_value:", type(total_value))

# Sales information
unit_price = "1500"
quantity_sold = "6"

# Type conversion for sales information
unit_price = float(unit_price)
quantity_sold = int(quantity_sold)

# Calculate total sales
total_sales = unit_price * quantity_sold
total_sales = str(total_sales)  # Convert total sales to string for display

# Display sales information
print("\n===== SALES INFORMATION =====")
print("Unit Price:", STORE_CURRENCY, unit_price)
print("Quantity Sold:", quantity_sold)
print("Total Sales:", STORE_CURRENCY, total_sales)

# Immutable and Mutable Data Types
product_name = "Laptop"
product_categories = ["Electronics", "Computers", "Gadgets"]
updated_product_name = product_name.replace("Laptop", "Desktop")
product_categories.append("Accessories")

# Display updated product information
print("\n===== UPDATED PRODUCT INFORMATION =====")
print("Initial Product Name:", product_name)
print("Updated Product Name:", updated_product_name)
print("Product Categories:", product_categories)

# Immutable data types are data types that cannot be changed after they are created. In this case, the string "Laptop" is immutable, so we create a new string "Desktop" and assign it to updated_product_name. The original product_name remains unchanged.
# Mutable data types are data types that can be changed after they are created. In this case, the list product_categories is mutable, so we can add a new category "Accessories" to the list without creating a new list.

# Mini ERP data report
is_paid = True  # Order status
total_value_text = str(total_value)  # Convert total value to string for display

print("\n===== MINI ERP DATA REPORT =====")
print("Store Name:", STORE_NAME)
print("product_name:", product_name)
print("Product Price:", product_price)
print("Product Quantity:", product_quantity)
print("Order status (Paid):", is_paid)
print("Date of Last Delivery:", last_delivery)
print("Total Value of Products:", STORE_CURRENCY, total_value_text)

# Display the types of the variables in the mini ERP data report
print("\n===== VARIABLE TYPES IN MINI ERP DATA REPORT =====")
print("STORE_NAME:", type(STORE_NAME))
print("product_name:", type(product_name))
print("product_price:", type(product_price))
print("product_quantity:", type(product_quantity))
print("is_paid:", type(is_paid))
print("last_delivery:", type(last_delivery))
print("total_value:", type(total_value))