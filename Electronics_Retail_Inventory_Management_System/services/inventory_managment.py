from uuid import uuid4

from models.product import Product
from models.transaction import Transaction


class InventoryManager:

    def __init__(self, storage):
        self.storage = storage
        self.products = storage.load_products()

    def add_product(self, code, name, category, price, quantity):
        if any(product.code == code for product in self.products):
            raise ValueError("A product with this code already exists.")

        product = Product(code, name, category, price, quantity)
        self.products.append(product)
        self.storage.save_products(self.products)

    def view_products(self):
        return self.products

    def search_product(self, code):
        for product in self.products:
            if product.code == code:
                return product
        return None

    def receive_stock(self, code, amount):
        product = self._find_product(code)
        product.receive_stock(amount)
        self.storage.save_products(self.products)
        self._record_transaction("restock", product, amount)

    def record_sale(self, code, amount):
        product = self._find_product(code)
        product.record_sale(amount)
        self.storage.save_products(self.products)
        self._record_transaction("sale", product, amount)

    def calculate_total_inventory_value(self):
        return sum(product.calculate_total_value() for product in self.products)

    def _find_product(self, code):
        for product in self.products:
            if product.code == code:
                return product
        raise LookupError("Product not found.")

    def _record_transaction(self, transaction_type, product, amount):
        transaction = Transaction(
            str(uuid4()),
            transaction_type,
            product.code,
            amount,
            amount * product.price,
        )
        transactions = self.storage.load_transactions()
        transactions.append(transaction)
        self.storage.save_transactions(transactions)