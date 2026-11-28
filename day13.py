#classes and objects in oop
class Product:
    def __init__(self,code,name,price,quantity):
        self.code = code
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"Product Code: {self.code}")
        print(f"Product Name: {self.name}")
        print(f"Product Price: {self.price:,.2f}")
        print(f"Product Quantity: {self.quantity}")

    def calculate_value(self):
        return self.price * self.quantity

    def receive_stock(self,amount):
        if amount > 0:
            self.quantity += amount
            print("Stock received...")
            print(f"Updated quantity: {self.quantity}")
        else:
            print("Invalid restocking amount!")

    def record_sale(self,amount):
        if amount > 0 and amount <= self.quantity:
            self.quantity -= amount
            print("Sales recorded...")
            print(f"Remaining quantity: {self.quantity}")
        else:
            print("Invalid sales amount or Insufficient stock level!!")
    

mouse = Product("P001", "Wireless Mouse", 750, 20)
keyboard = Product("P002", "Keyboard", 1200, 15)
monitor = Product("P003", "Monitor", 8500, 8)

mouse.display_info()
print(f"ETB {mouse.calculate_value()}")
mouse.record_sale(3)
print()
keyboard.display_info()
print(f"ETB {keyboard.calculate_value()}")
keyboard.receive_stock(5)
print()
monitor.display_info()
print(f"ETB {monitor.calculate_value()}")
print()

