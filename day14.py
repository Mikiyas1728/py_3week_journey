#Encapsulation exercise
class Product:
    store_name = "Tech-store"
    def __init__(self,code,name,price,quantity):
        self.code = code
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self,new_price):
        if new_price >= 0:
            self._price = new_price
        else:
            raise ValueError("Price cannot be negative!!")

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self,amount):
        if amount >= 0:
            self._quantity = amount
        else:
            raise ValueError("Quantity cannot be negative!!")

    @property
    def inventory_value(self):
        return self.price * self.quantity

    def receive_stock(self,amount):
        if amount > 0:
            self.quantity += amount
            print("Stock received...")
            print(f"Updated quantity: {self.quantity}")
        else:
            print("Invalid restocking amount!")

    @classmethod
    def change_store_name(cls,new_name):
        cls.store_name = new_name    

    def display_info(self):
        print(f"Store Name: {self.store_name}")
        print(f"Product Code: {self.code}")
        print(f"Product Name: {self.name}")
        print(f"Product Price: {self.price:,.2f}")
        print(f"Product Quantity: {self.quantity}")

mouse = Product("P001", "Wireless Mouse", 750, 20)
keyboard = Product("P002", "Keyboard", 1200, 15)
monitor = Product("P003", "Monitor", 8500, 8)

mouse.display_info()
mouse.price = 700
print(f"Updated price: {mouse.price}")
print(f"Inventory Value: ETB {mouse.inventory_value:,.2f}")
print()
keyboard.display_info()
keyboard.quantity = 5
print(f"Updated quantity: {keyboard.quantity}")
print(f"Inventory Value: ETB {keyboard.inventory_value:,.2f}")
print()
monitor.display_info()
monitor.receive_stock(5)
print(f"Inventory Value: ETB {monitor.inventory_value:,.2f}")
print()
Product.change_store_name("MY-tech_store")
print(mouse.store_name)
print(keyboard.store_name)
print(monitor.store_name)