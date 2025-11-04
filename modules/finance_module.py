finance_data = {
    "expenses": [
        {"category": "Office Supplies", "amount": 8000},
        {"category": "Salaries", "amount": 250000},
        {"category": "Maintenance", "amount": 12000}
    ]
}

import heapq
from collections import deque

class FinanceModule:
    def __init__(self):
        self.payroll = {}  # emp_id → salary
        self.expenses = []  # min-heap for quick min/max operations
        self.transactions = deque()  # record transactions in order

    def set_salary(self, emp_id, salary):
        self.payroll[emp_id] = salary

    def process_salary(self, emp_id):
        if emp_id in self.payroll:
            amount = self.payroll[emp_id]
            self.transactions.append((emp_id, amount))
            heapq.heappush(self.expenses, amount)
            print(f"Salary of ₹{amount} processed for {emp_id}.")
        else:
            print("Employee not found in payroll.")

    def total_expense(self):
        return sum(self.expenses)
