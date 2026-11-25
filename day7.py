# initial variables
product_name = "Laptop"
product_quantity = 5
minimum_stock_quantity = 2

# stock level 
if product_quantity > 0 :
    print("Product is Available")
    if product_quantity < minimum_stock_quantity :
        print("Low Stock : Restock!!")
elif product_quantity <= 0:
    print("Product Out of Stock!!")

# inventory level
print()
if product_quantity <= 0 :
    print("Inventory Status: Out of Stock!!")
    print("Action: Order products NOW")
elif product_quantity <= 5 :
    print("Inventory Status: Critical Stock")
    print("Action: Order products Soon")
elif product_quantity <= 20 :
    print("Inventory Status: Low Stock")
    print("Action: May need to order products soon")
elif product_quantity > 20 :
    print("Inventory Status: Healthy Stock")
    print("Action: No need to order products")

# Discoun calculation
purchase_amount = 2000;

if purchase_amount < 2000:
    discount_amount = purchase_amount *0
elif purchase_amount < 5000:
    discount_amount = purchase_amount*0.05
elif purchase_amount < 10000:
    discount_amount = purchase_amount*0.1
else:
    discount_amount = purchase_amount*0.15

final_amount = purchase_amount - discount_amount

# Display discount info
print()
print(f"Purchase Amount: {purchase_amount}")
print(f"Discount Amount: {discount_amount}")
print(f"Final Amount: {final_amount}")
print()

stock_quantity = 20
order_quantity = 5
is_customer_active = True
is_paid = False
has_credit_approved = True

# Order approval
if is_customer_active:
    if order_quantity <= stock_quantity:
        if is_paid or has_credit_approved:
            print("Order Approved..")
        else:
            print("Order Rejected")
    else:
        print("Order Rejected")
else:
    print("Order Rejected")

product_name = "Wireless Mouse"
stock_quantity = 4
minimum_stock = 10
supplier_available = True

# purchase management 
if stock_quantity < minimum_stock:
    if supplier_available:
        if stock_quantity == 0:
            print("Out of Stock, Create Purchase Request Now")
        else:
            print("Running Out of Stock, Create Purchase Request")
    else:
        print("Find Another Supplier")
else:
    print("No Purchase Required")
print()
print(f"Product Name: {product_name}")
print(f"Current Stock Quantity: {stock_quantity}")