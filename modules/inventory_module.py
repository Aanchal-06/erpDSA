# modules/inventory_module.py
# Inventory Module using a Dictionary (HashMap) for fast item lookup

inventory_data = {
    "I001": {"name": "Laptop", "category": "Electronics", "quantity": 10, "price": 55000},
    "I002": {"name": "Office Chair", "category": "Furniture", "quantity": 25, "price": 4500},
    "I003": {"name": "Notebook", "category": "Stationery", "quantity": 100, "price": 45},
    "I004": {"name": "Mouse", "category": "Electronics", "quantity": 40, "price": 800},
    "I005": {"name": "Whiteboard", "category": "Office Supplies", "quantity": 8, "price": 1200}
}

class InventoryNode:
    def __init__(self, product_id, name, qty):
        self.product_id = product_id
        self.name = name
        self.qty = qty
        self.left = self.right = None

class InventoryModule:
    def __init__(self):
        self.root = None

    def insert(self, root, product_id, name, qty):
        if root is None:
            return InventoryNode(product_id, name, qty)
        if product_id < root.product_id:
            root.left = self.insert(root.left, product_id, name, qty)
        else:
            root.right = self.insert(root.right, product_id, name, qty)
        return root

    def add_product(self, product_id, name, qty):
        self.root = self.insert(self.root, product_id, name, qty)
        print(f"Product {name} added.")

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(f"{root.product_id}: {root.name} ({root.qty})")
            self.inorder(root.right)

    def show_inventory(self):
        self.inorder(self.root)
