from flask import Flask, jsonify, request, render_template, redirect, url_for, session
from functools import wraps
from datetime import timedelta

from modules import hr_module, inventory_module, finance_module, report as report_module

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.permanent_session_lifetime = timedelta(days=7)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET','POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'admin123':
            session['user'] = username
            return redirect(url_for('index'))
        else:
            error = 'Invalid credentials'
    return render_template('login.html', error=error)

@app.route('/logout')
@login_required
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    return render_template('index.html', user=session['user'])

@app.route('/hr')
@login_required
def hr():
    return render_template('hr.html', user=session['user'])

@app.route('/api/hr', methods=['GET','POST','PUT','DELETE'])
@login_required
def api_hr():
    if request.method == 'GET':
        return jsonify(hr_module.get_all())
    data = request.get_json()
    if request.method == 'POST':
        hr_module.add_employee(data)
        return jsonify({'status':'added'})
    elif request.method == 'PUT':
        if hr_module.update_employee(data['id'], data):
            return jsonify({'status':'updated'})
        return jsonify({'status':'not found'}), 404
    elif request.method == 'DELETE':
        emp_id = request.args.get('id')
        hr_module.delete_employee(emp_id)
        return jsonify({'status':'deleted'})

@app.route('/inventory')
@login_required
def inventory():
    return render_template('inventory.html', user=session['user'])

@app.route('/api/inventory', methods=['GET','POST','PUT','DELETE'])
@login_required
def api_inventory():
    if request.method == 'GET':
        return jsonify(inventory_module.get_all())
    data = request.get_json()
    if request.method == 'POST':
        inventory_module.add_product(data)
        return jsonify({'status':'added'})
    elif request.method == 'PUT':
        if inventory_module.update_product(data['item_id'], data):
            return jsonify({'status':'updated'})
        return jsonify({'status':'not found'}), 404
    elif request.method == 'DELETE':
        prod_id = request.args.get('item_id')
        inventory_module.delete_product(prod_id)
        return jsonify({'status':'deleted'})

@app.route('/finance')
@login_required
def finance():
    return render_template('finance.html', user=session['user'])

@app.route('/api/finance', methods=['GET','POST','PUT'])
@login_required
def api_finance():
    if request.method == 'GET':
        return jsonify(finance_module.get_all())
    data = request.get_json()
    if request.method == 'POST':
        finance_module.add_transaction(data)
        return jsonify({'status':'added'})
    elif request.method == 'PUT':
        if finance_module.update_transaction(data['transaction_id'], data):
            return jsonify({'status':'updated'})
        return jsonify({'status':'not found'}), 404

@app.route('/report')
@login_required
def report():
    rep = report_module.generate_report()
    return render_template('report.html', report=rep, user=session['user'])

if __name__ == '__main__':
    app.run(debug=True)
