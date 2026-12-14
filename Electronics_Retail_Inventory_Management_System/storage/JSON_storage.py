import json
from pathlib import Path

from models.product import Product
from models.transaction import Transaction


class JSONStorage:

    def __init__(self):
        self.products_file = Path("data/products.json")
        self.transactions_file = Path("data/transactions.json")

    def load_products(self):
        try:
            with self.products_file.open("r", encoding="utf-8") as file:
                product_data = json.load(file)
                return [
                    Product(
                        item["code"],
                        item["name"],
                        item.get("category", "Uncategorized"),
                        item["price"],
                        item["quantity"],
                    )
                    for item in product_data
                ]
        except FileNotFoundError:
            return []

    def save_products(self, products):
        product_data = [product.to_dict() for product in products]
        self.products_file.parent.mkdir(parents=True, exist_ok=True)
        with self.products_file.open("w", encoding="utf-8") as file:
            json.dump(product_data, file, indent=4)

    def load_transactions(self):
        try:
            with self.transactions_file.open("r", encoding="utf-8") as file:
                transaction_data = json.load(file)
                return [Transaction.from_dict(item) for item in transaction_data]
        except FileNotFoundError:
            return []

    def save_transactions(self, transactions):
        transaction_data = [transaction.to_dict() for transaction in transactions]
        self.transactions_file.parent.mkdir(parents=True, exist_ok=True)
        with self.transactions_file.open("w", encoding="utf-8") as file:
            json.dump(transaction_data, file, indent=4)