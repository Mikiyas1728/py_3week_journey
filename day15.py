class Product:
    def __init__(self,code,name,price,quantity,supplier):
        self.code = code
        self.name = name
        self.price = price
        self.quantity = quantity
        self.supplier = supplier

    def display_info(self):
        print(f"Product Code: {self.code}")
        print(f"Product Name: {self.name}")
        print(f"Product Price: ETB {self.price:,.2f}")
        print(f"Product Quantity: {self.quantity}")
        print(f"Supplier name: {self.supplier.name}")
        print(f"Supplier city: {self.supplier.city}")

    def calculate_value(self):
        return self.price * self.quantity

class ElectronicProduct(Product):
    def __init__(self,code,name,price,quantity,supplier,warranty_month):
        super().__init__(code,name,price,quantity,supplier)
        if warranty_month < 0:
            raise ValueError("Warranty cannot be negative.")
        else:
            self.warranty_month = warranty_month

    def display_info(self):
        super().display_info()
        print(f"Warranty Months: {self.warranty_month}")

class DiscountedProduct(Product):
    def __init__(self,code,name,price,quantity,supplier,discount_percent):
        super().__init__(code,name,price,quantity,supplier)
        if not 0 <= discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100.")
        else:
            self.discount_percent = discount_percent

    def get_selling_price(self):
        discount_amount = self.price * (self.discount_percent / 100)
        selling_price = self.price - discount_amount
        return selling_price

    def display_info(self):
        super().display_info()
        print(f"Original Price: ETB {self.price:,.2f}")
        print(f"Discount: {self.discount_percent}%")
        print(f"Selling Price: ETB {self.get_selling_price():,.2f}")

    def calculate_value(self):
        return self.get_selling_price() * self.quantity


class Supplier:
    def __init__(self,name,city):
        self.name = name
        self.city = city        



supplier1 = Supplier("Addis Tech Supplies", "Addis Ababa")
products = [
    Product("P001", "Mouse", 750, 20, supplier1),
    ElectronicProduct("P002", "Laptop", 15000, 20, supplier1,12),
    DiscountedProduct("P003", "Keyboard", 1200, 20, supplier1,10)
]

for product in products:
    product.display_info()
    print("===============================")
    print(f"Inventory Value: ETB {product.calculate_value():,.2f}")
    print("===============================")
    print()