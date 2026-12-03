#exception handling example
class Product:
    def  __init__(self,code,name,price,quantity):
        self.code = code
        self.name = name.strip()
        if not self.name:
            raise ValueError("Product name can not be empty!!")
        self.price = price
        if self.price < 0:
            raise ValueError("Product price can not be negative!!")
        self.quantity = quantity
        if self.quantity < 0:
            raise ValueError("Product quantity can not be negative!!")

    def display_info(self):
        print(f"Product Code: {self.code}")
        print(f"Product Name: {self.name}")
        print(f"Product Price: {self.price}")
        print(f"Product Quantity: {self.quantity}")
        print("-----------------------------")

    def receive_stock(self,amount):
        if amount <= 0:
            raise ValueError("Invalid restocking amount!!")
        else:
            self.quantity += amount

    def record_sale(self,amount):
        if amount <= 0:
            raise ValueError("Invalid sales amount: negative number")
        elif amount > self.quantity:
            raise ValueError("Invalid sales amount: over available stock")
        else:
            self.quantity -= amount

    def calculate_value(self):
        return self.price * self.quantity

    
mouse = Product("pro001","mouse",900,5)
keyboard = Product("pro002","keyboard",1500,10)
laptop = Product("pro003","laptop",10000,5)

products = {
    "pro001": mouse,
    "pro002": keyboard,
    "pro003": laptop
}

while True:
        try:
            print("1. Display product info")
            print("2. Receive stock")
            print("3. Record sale")
            print("4. Calculate value")
            print("5. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                mouse.display_info()
                keyboard.display_info()
                laptop.display_info()
            elif choice == 2:
                code = input("Enter the product code to receive stock: ").strip().lower()
                if code not in products:
                    raise ValueError("Invalid product code!!")
                amount = int(input("Enter the amount to receive: "))
                products[code].receive_stock(amount)
            elif choice == 3:
                code = input("Enter the product code to record sale: ").strip().lower()
                if code not in products:
                    raise ValueError("Invalid product code!!")
                amount = int(input("Enter the amount to sell: "))
                products[code].record_sale(amount)
            elif choice == 4:
                print(f"Mouse total value: {mouse.calculate_value()}")
                print(f"Keyboard total value: {keyboard.calculate_value()}")
                print(f"Laptop total value: {laptop.calculate_value()}")
            elif choice == 5:
                break
            else:
                print("Invalid choice!!")
    
        except (ValueError, TypeError) as error:
            print(f"Error: {error}")
        else:
            print("Operation completed successfully!!")
        
print("Thank you for using the product management system!!")