# hr_module.py
HR_DATA = [
    {'id': 'E001', 'name': 'Alice Smith', 'department': 'Finance', 'position': 'Analyst', 'salary': 50000},
    {'id': 'E002', 'name': 'Bob Jones', 'department': 'HR', 'position': 'Manager', 'salary': 60000}
]

def binary_search_employees(arr, emp_id):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid]['id'] == emp_id:
            return mid
        elif arr[mid]['id'] < emp_id:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def get_all():
    return HR_DATA

def get_employee(emp_id):
    idx = binary_search_employees(HR_DATA, emp_id)
    if idx != -1:
        return HR_DATA[idx]
    return None

def add_employee(emp):
    idx = binary_search_employees(HR_DATA, emp['id'])
    if idx != -1:
        # employee already exists, update
        HR_DATA[idx].update(emp)
    else:
        # insert in sorted order
        i = 0
        while i < len(HR_DATA) and HR_DATA[i]['id'] < emp['id']:
            i += 1
        HR_DATA.insert(i, emp)

def update_employee(emp_id, new_data):
    idx = binary_search_employees(HR_DATA, emp_id)
    if idx != -1:
        HR_DATA[idx].update(new_data)
        return True
    return False

def delete_employee(emp_id):
    idx = binary_search_employees(HR_DATA, emp_id)
    if idx != -1:
        HR_DATA.pop(idx)
        return True
    return False
