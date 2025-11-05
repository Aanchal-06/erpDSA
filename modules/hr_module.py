import json
import os

HR_DATA_FILE = 'hr_data.json'

class HashTable:
    def __init__(self):
        self.size = 50
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx][i] = (key, value)
                return
        self.table[idx].append((key, value))

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        for i, (k, _) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx].pop(i)
                return True
        return False

    def get_all(self):
        all_items = []
        for bucket in self.table:
            all_items.extend([v for k, v in bucket])
        return all_items

hash_map = HashTable()

def _read_data():
    if not os.path.exists(HR_DATA_FILE):
        with open(HR_DATA_FILE, 'w') as f:
            json.dump([], f)
    with open(HR_DATA_FILE, 'r') as f:
        return json.load(f)

def _write_data(data_list):
    with open(HR_DATA_FILE, 'w') as f:
        json.dump(data_list, f, indent=4)

def load_to_hash():
    data = _read_data()
    for emp in data:
        hash_map.insert(emp['id'], emp)

def save_from_hash():
    all_emps = hash_map.get_all()
    _write_data(all_emps)

def add_employee(emp):
    hash_map.insert(emp['id'], emp)
    save_from_hash()

def update_employee(emp_id, new_data):
    existing = hash_map.get(emp_id)
    if existing is None:
        return False
    existing.update(new_data)
    hash_map.insert(emp_id, existing)
    save_from_hash()
    return True

def delete_employee(emp_id):
    res = hash_map.delete(emp_id)
    if res:
        save_from_hash()
    return res

def get_all():
    return hash_map.get_all()

def find_employee(emp_id):
    return hash_map.get(emp_id)

# Load data on module import
load_to_hash()
