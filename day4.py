# This is a sample code to demonstrate variable assignment in Python
product_name = "wireless mouse"
product_category = "electronics"
product_brand = "logitech"
product_price = 1500.567
product_code = "PRD-2026-015"
Product_Description = "Gaming Mouse for PC gaming"

# Formatting the variables
product_name = product_name.title()  # Convert product name to title case
product_category = product_category.upper()  # Convert product category to uppercase
product_brand = product_brand.capitalize()  # Convert product brand to capitalize case

# Display product information
print("\n========== Product Information ==========")
print(f"Product Name: {product_name}")
print(f"Product Category: {product_category}")
print(f"Product Brand: {product_brand}")
print(f"Product Price: {product_price :.2f}")  # Format price to 2 decimal places

# Extracting information from product code
product_category = product_code[0:3]  # Extracting the first three characters of product code
product_year = product_code[4:8]  # Extracting the year from product code
product_number = product_code[-3:]  # Extracting the product number from product code

# Display extracted information
print(f"Product Code: {product_code}")
print(f"Product Category (from code): {product_category}")
print(f"Product Year (from code): {product_year}")
print(f"Product Number (from code): {product_number}")

# Customer information
customer_name = "  mIKiyas tADESSE  "
customer_city = "  aDDIS aBABA  "

# Clean and format customer information
cleaned_customer_name = customer_name.strip().title()  # Clean and format customer name
cleaned_customer_city = customer_city.strip().title()  # Clean and format customer city

# Display customer information
print("\n========== Customer Information ==========")
print(f"Customer Name: {cleaned_customer_name}")
print(f"Customer City: {cleaned_customer_city}")
print("\n========== Product Description ==========")
print(f"Product Description (uppercase): {Product_Description.upper()}")  # Display product description in uppercase
print(f"Product Description (lowercase): {Product_Description.lower()}")  # Display product description in lowercase
print(f"Product Description ('o' Count): {Product_Description.count('o')}")  # Count occurrences of 'o' in product description
print(f"Product Description (starts with 'Gaming'): {Product_Description.startswith('Gaming')}")  # Check if product description ends with 'gaming'
print(f"Product Description (ends with 'pc'): {Product_Description.endswith('pc')}")  # Check if product description ends with 'pc'
print(f"Product Description (replace): {Product_Description.replace('gaming', 'working')}")  # Replace 'gaming' with 'working'
print("==========================================")

STORE_NAME = "Tech Store"
store_currency = "ETB"
customer_name = "  abebe kebede "
product_name = "wireless keyboard"
product_code = "PRD-2026-025"

unit_price = 2500.50
quantity = 3

cleaned_customer_name = customer_name.strip().title()
product_category = product_code[0:3]
product_year = product_code[4:8]
total_price = unit_price * quantity
Product_Description = "Wireless mechanical keyboard good for gaming and programming"

print(f"\n=========={STORE_NAME}==========")
print(f"Customer Name: {cleaned_customer_name}")
print(f"Product Category: {product_name.title()}")
print(f"Product Code: {product_code}")
print(f"Catagory: {product_category}")
print(f"Year: {product_year}")
print(f"Product Description: {Product_Description.replace('good','best')}")
print(f"Description Length: {len(Product_Description)}")
print(f"Contains 'Keyboard': {'keyboard' in Product_Description.lower()}")
print(f"Unit Price: {unit_price :,.2f}")
print(f"Quantity: {quantity}")
print("---------------------------------")
print(f"Total Price: {store_currency}{total_price :,.2f}")
print("=================================")