# finance_module.py
import json
import os
from collections import deque

FINANCE_DATA_FILE = 'finance_data.json'

class TransactionQueue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if self.queue:
            return self.queue.popleft()
        return None

    def get_all(self):
        return list(self.queue)

    def find(self, txn_id):
        for txn in self.queue:
            if txn['transaction_id'] == txn_id:
                return txn
        return None

    def update(self, txn_id, new_data):
        for i, txn in enumerate(self.queue):
            if txn['transaction_id'] == txn_id:
                updated = txn.copy()
                updated.update(new_data)
                self.queue[i] = updated
                return True
        return False

    def clear(self):
        self.queue.clear()

transaction_queue = TransactionQueue()

def _read_data():
    if not os.path.exists(FINANCE_DATA_FILE):
        with open(FINANCE_DATA_FILE, 'w') as f:
            json.dump([], f)
    with open(FINANCE_DATA_FILE, 'r') as f:
        return json.load(f)

def _write_data(data_list):
    with open(FINANCE_DATA_FILE, 'w') as f:
        json.dump(data_list, f, indent=4)

SAMPLE_TRANSACTIONS = [
    {'transaction_id': 'T001', 'employee_id': 'E001', 'type': 'Salary', 'amount': 52000, 'month': 'October', 'status': 'Paid'},
    {'transaction_id': 'T002', 'employee_id': 'E002', 'type': 'Reimbursement', 'amount': 1200, 'month': 'October', 'status': 'Processed'},
]

def load_to_queue():
    data = _read_data()
    if not data:
        data = SAMPLE_TRANSACTIONS
        _write_data(data)
    transaction_queue.clear()
    for txn in data:
        transaction_queue.enqueue(txn)

def save_from_queue():
    all_txns = transaction_queue.get_all()
    _write_data(all_txns)

def add_transaction(txn):
    transaction_queue.enqueue(txn)
    save_from_queue()

def update_transaction(txn_id, new_data):
    res = transaction_queue.update(txn_id, new_data)
    if res:
        save_from_queue()
    return res

def get_all():
    return transaction_queue.get_all()

def find_transaction(txn_id):
    return transaction_queue.find(txn_id)

# Load sample data at module import
load_to_queue()
