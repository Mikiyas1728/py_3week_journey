class Supplier:
    def __init__(self, supplier_id, name, contact_info):
        self.supplier_id = supplier_id
        self.name = name
        self.contact_info = contact_info

    def get_supplier_details(self):
        return {
            "supplier_id": self.supplier_id,
            "name": self.name,
            "contact_info": self.contact_info
        }