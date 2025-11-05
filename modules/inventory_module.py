import json
import os

INVENTORY_DATA_FILE = 'inventory_data.json'

def _read_data():
    if not os.path.exists(INVENTORY_DATA_FILE):
        with open(INVENTORY_DATA_FILE, 'w') as f:
            json.dump([], f)
    with open(INVENTORY_DATA_FILE, 'r') as f:
        return json.load(f)

def _write_data(data):
    with open(INVENTORY_DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_product(prod):
    data = _read_data()
    data.append(prod)
    _write_data(data)

def update_product(prod_id, new_data):
    data = _read_data()
    for i, prod in enumerate(data):
        if prod['item_id'] == prod_id:
            data[i].update(new_data)
            _write_data(data)
            return True
    return False

def delete_product(prod_id):
    data = _read_data()
    data = [prod for prod in data if prod['item_id'] != prod_id]
    _write_data(data)

def get_all():
    return _read_data()

def find_product(prod_id):
    data = _read_data()
    for prod in data:
        if prod['item_id'] == prod_id:
            return prod
    return None
