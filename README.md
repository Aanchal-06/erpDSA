# erpDSA — Mini ERP System

A lightweight, web-based **Enterprise Resource Planning (ERP)** system built with Python (Flask). Designed to manage core business operations — HR, Inventory, and Finance — through a clean dashboard interface with session-based authentication.

---

## Project Structure

```
erpDSA/
├── app.py                  # Main Flask application & route definitions
├── hr_data.json            # HR records data store
├── inventory_data.json     # Inventory records data store
├── finance_data.json       # Finance transaction data store
├── modules/
│   ├── hr_module.py        # HR logic (CRUD operations)
│   ├── inventory_module.py # Inventory logic (CRUD operations)
│   ├── finance_module.py   # Finance logic (CRUD operations)
│   └── report.py           # Report generation logic
├── templates/              # HTML templates (Jinja2)
│   ├── login.html
│   ├── index.html
│   ├── hr.html
│   ├── inventory.html
│   ├── finance.html
│   └── report.html
├── static/                 # CSS and JavaScript files
└── data/                   # Additional data files
```

---

## Features

- 🔐 **Authentication** — Login/logout with session management (sessions persist for 7 days)
- 👥 **HR Module** — Add, view, update, and delete employee records
- 📦 **Inventory Module** — Manage product/item stock with full CRUD support
- 💰 **Finance Module** — Track and manage financial transactions
- 📊 **Report Generation** — Unified report aggregating data from all three modules
- 🔒 **Route Protection** — All pages are secured with a `@login_required` decorator
- 🌐 **REST API** — Each module exposes a JSON API endpoint

---

## Tech Stack

| Layer       | Technology          |
|-------------|---------------------|
| Backend     | Python 3, Flask     |
| Frontend    | HTML, CSS, JavaScript |
| Data Store  | JSON files          |
| Auth        | Flask Sessions      |
| Templating  | Jinja2              |

---

## Getting Started

### Prerequisites

- Python 3.x
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Aanchal-06/erpDSA.git
   cd erpDSA
   ```

2. **Install dependencies**
   ```bash
   pip install flask
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in your browser**
   ```
   http://127.0.0.1:5000
   ```

---

## Login Credentials

| Username | Password  |
|----------|-----------|
| `admin`  | `admin123` |

---

## API Endpoints

### HR
| Method   | Endpoint     | Description            |
|----------|--------------|------------------------|
| `GET`    | `/api/hr`    | Get all employees      |
| `POST`   | `/api/hr`    | Add a new employee     |
| `PUT`    | `/api/hr`    | Update an employee     |
| `DELETE` | `/api/hr`    | Delete an employee     |

### Inventory
| Method   | Endpoint          | Description         |
|----------|-------------------|---------------------|
| `GET`    | `/api/inventory`  | Get all products    |
| `POST`   | `/api/inventory`  | Add a new product   |
| `PUT`    | `/api/inventory`  | Update a product    |
| `DELETE` | `/api/inventory`  | Delete a product    |

### Finance
| Method | Endpoint        | Description              |
|--------|-----------------|--------------------------|
| `GET`  | `/api/finance`  | Get all transactions     |
| `POST` | `/api/finance`  | Add a new transaction    |
| `PUT`  | `/api/finance`  | Update a transaction     |

---

## Notes

- Data is stored in local JSON files — no database setup required.
- This is a college/educational project demonstrating modular Flask design, REST API structure, and session-based authentication.
- The secret key and credentials are hardcoded for simplicity; do not use in production.

---
