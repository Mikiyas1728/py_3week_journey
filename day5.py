# product Informaion
store_currency = "ETB"
product_name = "Laptop"
unit_price = 45000
quantity = 4

# Print product details
print("===========================")
print(f"Product Name: {product_name}")
print(f"Product Price: {unit_price}")
print(f"Quantity: {quantity}")
print("===========================")
# Total product value
total_value = unit_price * quantity
total_value_for_two = unit_price * 2
remainder = quantity % 3
quantity_squared = quantity ** 2

# Print calculations
print("\n===========================")
print(f"Total value: {store_currency} {total_value:,.2f}")
print(f"Total value of two product: {store_currency}{total_value_for_two:,.2f}")
print(f"Remainder: {remainder}")
print(f"Quantity Squared: {quantity_squared}")
print("===========================")

# New product
product_name = "Keyboard"
product_price = 12000
discount_rate = 0.15

# Discount calculations
discount_amount = product_price * discount_rate
final_price = product_price - discount_amount

# Print Discount
print("\n===========================")
print(f"Initial Price: {store_currency}{product_price:,.2f}")
print(f"Discounted Price: {store_currency}{discount_amount:,.2f}")
print(f"Final price: {store_currency}{final_price:,.2f}")
print("===========================")

# Stock informaion
stock_quantity = 15
requested_quantity = 10
minimum_stock = 5

is_available = stock_quantity > 0
is_enough = stock_quantity >= requested_quantity
need_restock = stock_quantity <= minimum_stock
print("\n===========================")
print(f"Product Available? {is_available}")
print(f"Available product is enough? {is_enough}")
print(f"product Need Restocking? {need_restock}")
print("===========================")

is_active = True
is_paid = False
stock_quantity = 20
is_available = stock_quantity > 0
has_credit_approved = True

can_deliver = (
    is_active 
    and is_available 
    and (is_paid or has_credit_approved)
)
print("\n===========================")
print(f"Product active and available: {is_active and is_available}")
print(f"Payment or Credit approved: {is_paid or has_credit_approved}")
print(f"Payment Pending: {not is_paid}")
print(f"Can Deliver: {can_deliver}")
print("===========================")

product_name = "Smartphone"
stock_quantity = 30
print("===========================")
print(f"Current Stock Quantity: {stock_quantity}")
stock_quantity += 20
print(f"Current Stock Quantity(After +20): {stock_quantity}")
stock_quantity -= 12
print(f"Current Stock Quantity(After -12): {stock_quantity}")
stock_quantity *= 2
print(f"Current Stock Quantity(After *2): {stock_quantity}")
stock_quantity /= 2
print(f"Current Stock Quantity(After /2): {stock_quantity}")
print(f"Stock Greater than 20?: {stock_quantity > 20}")
print("===========================")

product_name = "Monitor"
unit_price = 12000
quantity = 5
discount_rate = 0.10
tax_rate = 0.15

sub_total = unit_price * quantity
discount_amount = sub_total * discount_rate
final_price_before_tax = sub_total - discount_amount
tax_amount = final_price_before_tax * tax_rate
final_payment = final_price_before_tax + tax_amount

print(f"\n========Sales Report for {product_name}==========")
print(f"SubTotal: {store_currency}{sub_total:,.2f}")
print(f"Discount (10%): {store_currency}{discount_amount:,.2f}")
print(f"After Discount: {store_currency}{final_price_before_tax:,.2f}")
print(f"Tax(15%): {store_currency}{tax_amount:,.2f}")
print(f"Final Payment: {store_currency}{final_payment:,.2f}")
print(f"Above 50,000: {final_payment > 50000}")
print("========================================")