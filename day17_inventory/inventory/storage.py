import json
from pathlib import Path

file_path = Path("data/products.json")
def load_products():
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            products = json.load(file)
            return products
    except FileNotFoundError as e:
        print(f"Error: {e}. Returning an empty list.")
        return []
    except json.JSONDecodeError:
        print("Error: products.json is empty or corrupted. Returning an empty list.")
def save_products(products):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(products, file, indent=4)
            return True
    except Exception as e:
        print(f"Error saving products: {e}")
        return False
