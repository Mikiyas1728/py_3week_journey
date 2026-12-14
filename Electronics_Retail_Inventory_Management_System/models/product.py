class Product:
    def __init__(self, code, name, category, price, quantity):
        if not code:
            raise ValueError("Product code is required.")
        if not name:
            raise ValueError("Product name is required.")
        if not category:
            raise ValueError("Product category is required.")
        if price <= 0:
            raise ValueError("Product price must be greater than zero.")
        if quantity < 0:
            raise ValueError("Product quantity cannot be negative.")

        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "code": self.code,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
        }

    def __str__(self):
        return (
            f"{self.code}: {self.name} ({self.category}) - "
            f"${self.price:.2f} each, quantity: {self.quantity}"
        )

    def calculate_total_value(self):
        return self.price * self.quantity

    def receive_stock(self, amount):
        if amount <= 0:
            raise ValueError("Restock amount must be greater than zero.")
        self.quantity += amount
        
    def record_sale(self, amount):
        if amount <= 0:
            raise ValueError("Sale amount must be greater than zero.")
        if amount > self.quantity:
            raise ValueError("Insufficient stock.")
        self.quantity -= amount
