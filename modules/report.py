import modules.hr_module as hr
import modules.finance_module as finance
import modules.inventory_module as inventory

def generate_report():
    employees = hr.get_all()
    transactions = finance.get_all()
    products = inventory.get_all()
    return {
        'total_employees': len(employees),
        'total_transactions': len(transactions),
        'total_financial_volume': sum(float(txn['amount']) for txn in transactions if 'amount' in txn),
        'total_products': len(products),
    }
