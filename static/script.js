// Utility function to reset a form by id
function resetForm(formId) {
  document.getElementById(formId).reset();
}

// ---------------- HR Module ---------------------
function loadHR() {
  fetch('/api/hr')
    .then(res => res.json())
    .then(data => {
      const tbody = document.querySelector('#hrTable tbody');
      tbody.innerHTML = '';
      data.forEach(emp => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${emp.id}</td>
          <td>${emp.name}</td>
          <td>${emp.department}</td>
          <td>${emp.position}</td>
          <td>${emp.salary}</td>
          <td>
            <button onclick="editHR('${emp.id}')">Edit</button>
            <button onclick="deleteHR('${emp.id}')">Delete</button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    });
}

document.getElementById('hrForm').onsubmit = function(e) {
  e.preventDefault();
  const formData = new FormData(this);
  const data = Object.fromEntries(formData);

  fetch('/api/hr', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  }).then(() => {
    loadHR();
    resetForm('hrForm');
  });
};

function editHR(id) {
  fetch('/api/hr')
    .then(res => res.json())
    .then(data => {
      const emp = data.find(e => e.id === id);
      if (!emp) return alert('Employee not found');
      const form = document.getElementById('hrForm');
      form.id.value = emp.id;
      form.name.value = emp.name;
      form.department.value = emp.department;
      form.position.value = emp.position;
      form.salary.value = emp.salary;
    });
}

function deleteHR(id) {
  if (!confirm(`Delete employee ${id}?`)) return;
  fetch(`/api/hr?id=${id}`, { method: 'DELETE' })
    .then(() => loadHR());
}

// ---------------- Inventory Module ----------------
function loadInventory() {
  fetch('/api/inventory')
    .then(res => res.json())
    .then(data => {
      const tbody = document.querySelector('#inventoryTable tbody');
      tbody.innerHTML = '';
      data.forEach(prod => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${prod.item_id}</td>
          <td>${prod.item_name}</td>
          <td>${prod.category}</td>
          <td>${prod.quantity}</td>
          <td>${prod.unit_price}</td>
          <td>${prod.supplier}</td>
          <td>
            <button onclick="editInventory('${prod.item_id}')">Edit</button>
            <button onclick="deleteInventory('${prod.item_id}')">Delete</button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    });
}

document.getElementById('inventoryForm').onsubmit = function(e) {
  e.preventDefault();
  const data = Object.fromEntries(new FormData(this));
  fetch('/api/inventory', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  }).then(() => {
    loadInventory();
    resetForm('inventoryForm');
  });
};

function editInventory(id) {
  fetch('/api/inventory')
    .then(res => res.json())
    .then(data => {
      const prod = data.find(p => p.item_id === id);
      if (!prod) return alert('Product not found');
      const form = document.getElementById('inventoryForm');
      form.item_id.value = prod.item_id;
      form.item_name.value = prod.item_name;
      form.category.value = prod.category;
      form.quantity.value = prod.quantity;
      form.unit_price.value = prod.unit_price;
      form.supplier.value = prod.supplier;
    });
}

function deleteInventory(id) {
  if (!confirm(`Delete product ${id}?`)) return;
  fetch(`/api/inventory?item_id=${id}`, { method: 'DELETE' })
    .then(() => loadInventory());
}

// ---------------- Finance Module -------------------
function loadFinance() {
  fetch('/api/finance')
    .then(res => res.json())
    .then(data => {
      const tbody = document.querySelector('#financeTable tbody');
      tbody.innerHTML = '';
      data.forEach(txn => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${txn.transaction_id}</td>
          <td>${txn.employee_id}</td>
          <td>${txn.type}</td>
          <td>${txn.amount}</td>
          <td>${txn.month}</td>
          <td>${txn.status}</td>
        `;
        tbody.appendChild(tr);
      });
    });
}

document.getElementById('financeForm').onsubmit = function(e) {
  e.preventDefault();
  const data = Object.fromEntries(new FormData(this));
  fetch('/api/finance', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  }).then(() => {
    loadFinance();
    resetForm('financeForm');
  });
};

// ---------------- Initialization --------------------
document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('hrTable')) loadHR();
  if (document.getElementById('inventoryTable')) loadInventory();
  if (document.getElementById('financeTable')) loadFinance();
});
