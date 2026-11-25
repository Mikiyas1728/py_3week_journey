# Store information
STORE_NAME = "Tech Store"
store_location = "Addis Ababa"
store_phone = "+251 911 123456"
store_manager = "Abebe Tesfaye"
STORE_CURRENCY = "ETB"

# Product information
product_name = "Laptop"
product_price = 45000
product_quantity = 10
TAX_RATE = 0.15  # 15% tax rate

# Calculate inventory value
total_value = product_price * product_quantity

# Display information
print("===== INVENTORY INFORMATION =====")
print("Store:", STORE_NAME)
print("Location:", store_location)
print("Phone:", store_phone)
print("Manager:", store_manager)
print("Currency:", STORE_CURRENCY)

# Display product information

print("Product:", product_name)
print("Price: ", STORE_CURRENCY, product_price)
print("Quantity:", product_quantity)
print("Total Inventory Value: ", STORE_CURRENCY, total_value)

# Update product information
product_price = 47000  # Updated price
product_quantity = 8   # Updated quantity
total_value = product_price * product_quantity  # Recalculate inventory value

# Display updated product information
print("\n===== UPDATED INVENTORY INFORMATION =====")
print("Product:", product_name)
print("Updated Price: ", STORE_CURRENCY, product_price)
print("Updated Quantity:", product_quantity)
print("Updated Total Inventory Value: ", STORE_CURRENCY, total_value)

# Calculate tax
tax_amount = total_value * TAX_RATE
price_with_tax = total_value + tax_amount
print("Tax Amount (15%): ", STORE_CURRENCY, tax_amount)
print("Price with Tax: ", STORE_CURRENCY, price_with_tax)