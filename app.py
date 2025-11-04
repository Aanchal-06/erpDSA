from datetime import timedelta
from flask import Flask, render_template, jsonify, request, redirect, url_for, session

# Import your data modules safely
try:
    from modules.hr_module import hr_data
    from modules.inventory_module import inventory_data
    from modules.finance_module import finance_data
except ImportError as e:
    print("⚠️ Import error:", e)
    hr_data = {}
    inventory_data = {}
    finance_data = {}

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.permanent_session_lifetime = timedelta(days=7)  # Keep session active for 7 days


# ---------- LOGIN SYSTEM ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember')

        if username == 'admin' and password == 'admin123':
            session['user'] = username
            if remember == 'yes':
                session.permanent = True
            else:
                session.permanent = False
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error='Invalid username or password.')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


# ---------- PROTECTED ROUTES ----------
@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')


@app.route('/hr')
def hr_page():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('hr.html')


@app.route('/inventory')
def inventory_page():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('inventory.html')


@app.route('/finance')
def finance_page():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('finance.html')


# ---------- API ENDPOINTS ----------
@app.route('/api/hr')
def get_hr_data():
    return jsonify(hr_data)


@app.route('/api/inventory')
def get_inventory_data():
    return jsonify(inventory_data)


@app.route('/api/finance')
def get_finance_data():
    if isinstance(finance_data, (list, dict)):
        return jsonify(finance_data)
    try:
        return jsonify(list(finance_data))
    except TypeError:
        return jsonify(finance_data)


# ---------- MAIN ----------
if __name__ == '__main__':
    print("🚀 Flask server running at: http://127.0.0.1:5000")
    app.run(debug=True, port=5001)
