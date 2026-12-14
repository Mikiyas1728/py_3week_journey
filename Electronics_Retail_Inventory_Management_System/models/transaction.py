class Transaction:
    def __init__(self, transaction_id, transaction_type, product_code, quantity, total_price):
        self.transaction_id = transaction_id
        self.type = transaction_type
        self.product_code = product_code
        self.quantity = quantity
        self.total_price = total_price

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "type": self.type,
            "product_code": self.product_code,
            "quantity": self.quantity,
            "total_price": self.total_price,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["transaction_id"],
            data["type"],
            data["product_code"],
            data["quantity"],
            data["total_price"],
        )