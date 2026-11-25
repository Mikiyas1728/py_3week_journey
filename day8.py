# Prints product num iterating in range of 1-11
for num in range(1,11):
        print(f"PRD-2026-{num:03d}")
print()

# calculate total sales for diffrent transation amounts
total_sales = 0
for transaction in range(1,6):
    if transaction == 1:
        transaction_amount = 1500
    elif transaction == 2:
        transaction_amount = 2000
    elif transaction == 3:
        transaction_amount = 3500
    elif transaction == 4:
        transaction_amount = 1000
    elif transaction == 5:
        transaction_amount = 2500

    total_sales += transaction_amount
    print(f"Transaction {transaction}: {transaction_amount}")
print(f"Total Sales: ETB {total_sales:,.2f}")
print()

product_name = "Wireless Mouse"
stock_quantity = 5
print(f"Product Name: {product_name}")

# loop that print stock quantity
while stock_quantity > 0:
    print(f"Remaining Stock: {stock_quantity}")
    stock_quantity -= 1
print(f"Product is out of stock....")
print()

# break and continue example
for num in range(1,11):
    if num == 4:
        print(f"Product {num} Skipped....")
        continue
    elif num == 8:
        print("Stopping product processing....")
        break
    print(f"Processing product {num}")
print()

product_name = "Keyboard"
stock_quantity = 4
minimum_stock = 3

# Inventory check example
inventory_check_counter = 1
while inventory_check_counter <= 5:
    print(f"Inventory Check: {inventory_check_counter}")
    print(f"Product name: {product_name}")
    print(f"Current Stock: {stock_quantity}")
    
    if stock_quantity == 0:
        print("Out of stock!!")
        break
    elif stock_quantity < minimum_stock:
        print("Restock required.")
    else:
        print("Stock Level: Healthy")
    print()
    stock_quantity -= 1
    inventory_check_counter +=1