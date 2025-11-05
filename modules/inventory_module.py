# inventory_module.py

class AVLNode:
    def __init__(self, product):
        self.product = product
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def balance_factor(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def insert_node(self, node, product):
        if not node:
            return AVLNode(product)

        if product['item_id'] < node.product['item_id']:
            node.left = self.insert_node(node.left, product)
        elif product['item_id'] > node.product['item_id']:
            node.right = self.insert_node(node.right, product)
        else:
            node.product = product  # Update existing
            return node

        node.height = 1 + max(self.height(node.left), self.height(node.right))
        balance = self.balance_factor(node)

        if balance > 1 and product['item_id'] < node.left.product['item_id']:
            return self.right_rotate(node)

        if balance < -1 and product['item_id'] > node.right.product['item_id']:
            return self.left_rotate(node)

        if balance > 1 and product['item_id'] > node.left.product['item_id']:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        if balance < -1 and product['item_id'] < node.right.product['item_id']:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node
    
    def insert(self, product):
        self.root = self.insert_node(self.root, product)

    def inorder_traversal(self, node, arr):
        if node:
            self.inorder_traversal(node.left, arr)
            arr.append(node.product)
            self.inorder_traversal(node.right, arr)

    def get_all_sorted(self):
        arr = []
        self.inorder_traversal(self.root, arr)
        return arr

    def search(self, node, item_id):
        if not node:
            return None
        if item_id == node.product['item_id']:
            return node.product
        elif item_id < node.product['item_id']:
            return self.search(node.left, item_id)
        else:
            return self.search(node.right, item_id)

    def find(self, item_id):
        return self.search(self.root, item_id)


avl_tree = AVLTree()

# Sample inventory data
SAMPLE_PRODUCTS = [
    {'item_id': 'P001', 'item_name': 'Laptop', 'category': 'Electronics', 'quantity': 12, 'unit_price': 60000, 'supplier': 'SupplierA'},
    {'item_id': 'P002', 'item_name': 'Smartphone', 'category': 'Electronics', 'quantity': 30, 'unit_price': 25000, 'supplier': 'SupplierB'},
    {'item_id': 'P003', 'item_name': 'Desk Chair', 'category': 'Furniture', 'quantity': 15, 'unit_price': 3500, 'supplier': 'SupplierC'},
]

# Load sample data on module import
for product in SAMPLE_PRODUCTS:
    avl_tree.insert(product)

def add_product(product):
    avl_tree.insert(product)

def get_all():
    return avl_tree.get_all_sorted()

def get_product(item_id):
    return avl_tree.find(item_id)

def update_product(item_id, new_data):
    product = avl_tree.find(item_id)
    if product:
        product.update(new_data)
        avl_tree.insert(product)
        return True
    return False

def delete_product(item_id):
    # deletion not implemented for brevity
    pass
