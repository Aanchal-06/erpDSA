import json
import os

FINANCE_DATA_FILE = 'finance_data.json'

def _read_data():
    if not os.path.exists(FINANCE_DATA_FILE):
        with open(FINANCE_DATA_FILE, 'w') as f:
            json.dump([], f)
    with open(FINANCE_DATA_FILE, 'r') as f:
        return json.load(f)

def _write_data(data):
    with open(FINANCE_DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_transaction(txn):
    data = _read_data()
    data.append(txn)
    _write_data(data)

def update_transaction(txn_id, new_data):
    data = _read_data()
    for i, txn in enumerate(data):
        if txn['transaction_id'] == txn_id:
            data[i].update(new_data)
            _write_data(data)
            return True
    return False

def get_all():
    return _read_data()

def find_transaction(txn_id):
    data = _read_data()
    for txn in data:
        if txn['transaction_id'] == txn_id:
            return txn
    return None
