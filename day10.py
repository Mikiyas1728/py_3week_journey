# dictionary and sets exercise
product = {
    "code" : "PRD001",
    "name": "Laptop",
    "category" : "Electronics",
    "price": 45000,
    "quantity": 10
    }
print(f"Product Name: {product["name"]}")
print(f"Product Price: {product["price"]}")
print(f"Product Quantity: {product["quantity"]}")
print()

for key, value in product.items():
    print(f"{key}: {value}")

print(f"Number of entries: {len(product)}")

product = {
    "code": "PRD002",
    "name": "Mouse",
    "price": 500,
    "quantity": 20
}
product.update({
    "price" : 600,
    "quantity" : 30,
    "supplier" : "xyz Trading",
    "category" : "Accessories"
})
print(product)
product.pop("supplier")
print(product)

products = [
    {
        "name": "Laptop",
        "price": 45000,
        "quantity": 10
    },
    {
        "name": "Mouse",
        "price": 500,
        "quantity": 20
    },
    {
        "name": "Keyboard",
        "price": 1500,
        "quantity": 15
    }
]

total_inventory_value = 0
for product in products:
    print(f"Product name: {product['name']}")
    print(f"Product Price: {product['price']}")
    print(f"Product Quantity: {product['quantity']}")
    print("=========================")
    inventory_value = product['price'] * product['quantity']
    print(f"Inventory Value: {inventory_value}")
    print("=========================")
    total_inventory_value += inventory_value
print("====================================")
print(f"Total Inventory value: {total_inventory_value}")
print("====================================")

categories = {
    "Electronics",
    "Furniture",
    "Clothing",
    "Electronics",
    "Accessories",
    "Furniture",
    "Electronics"
    }
for category in categories:
    print(category)
print("=========================")
print(f"Total numbers of categories {len(categories)}")
print("=========================")
categories.add("Food")
categories.discard("Clothing")

for category in categories:
    print(category)
print("=========================")

store_a_categories = {
    "Electronics",
    "Furniture",
    "Clothing"
}

store_b_categories = {
    "Electronics",
    "Accessories",
    "Food"
}

print(store_a_categories | store_b_categories)
print(store_a_categories & store_b_categories)
print(store_a_categories - store_b_categories)
print(store_b_categories - store_a_categories)

store_a_categories.add("Books")
print(store_a_categories)

all_categories = store_a_categories | store_b_categories
all_categories.add("Footwear")

print(all_categories)