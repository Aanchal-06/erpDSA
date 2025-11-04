# modules/hr_module.py

hr_data = {
    "employees": [
        {"name": "Aanchal Tamboli", "role": "Manager", "department": "HR"},
        {"name": "Riya Mehta", "role": "Recruiter", "department": "HR"},
        {"name": "Arjun Patel", "role": "Coordinator", "department": "HR"}
    ]
}

class HRModule:
    def __init__(self):
        self.employees = {}  # emp_id → {name, age, dept}

    def add_employee(self, emp_id, name, age, dept):
        self.employees[emp_id] = {"name": name, "age": age, "dept": dept}
        print(f"Employee {name} added.")

    def remove_employee(self, emp_id):
        if emp_id in self.employees:
            removed = self.employees.pop(emp_id)
            print(f"Removed: {removed['name']}")
        else:
            print("Employee not found.")

    def search_employee(self, emp_id):
        return self.employees.get(emp_id, "Not found")

    def list_all(self):
        for eid, info in self.employees.items():
            print(eid, info)
