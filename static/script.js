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

document.addEventListener("DOMContentLoaded", () => {
  const hrTableBody = document.querySelector("#hrTable tbody");
  const searchHrInput = document.getElementById("searchHrInput");
  const searchHrBtn = document.getElementById("searchHrBtn");
  const clearHrSearchBtn = document.getElementById("clearHrSearchBtn");

  function createHrRow(emp) {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${emp.id}</td>
      <td>${emp.name}</td>
      <td>${emp.department}</td>
      <td>${emp.position}</td>
      <td>${emp.salary}</td>
      <td><!-- actions --></td>
    `;
    return tr;
  }

  function loadEmployees(filteredList = null) {
    fetch("/api/hr")
      .then(res => res.json())
      .then(data => {
        hrTableBody.innerHTML = '';
        let list = filteredList !== null ? filteredList : data;
        if (!list || list.length === 0) {
          hrTableBody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No employees found.</td></tr>';
          return;
        }
        list.forEach(emp => hrTableBody.appendChild(createHrRow(emp)));
      });
  }

  searchHrBtn.onclick = e => {
    e.preventDefault();
    const id = searchHrInput.value.trim();
    if (!id) return alert("Please enter Employee ID to search");
    fetch("/api/hr")
      .then(res => res.json())
      .then(data => {
        const filtered = data.filter(emp => emp.id === id);
        hrTableBody.innerHTML = '';
        if (!filtered.length) {
          alert("No employee found with that ID");
          hrTableBody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No employees found.</td></tr>';
        } else {
          filtered.forEach(emp => hrTableBody.appendChild(createHrRow(emp)));
        }
        clearHrSearchBtn.style.display = "inline-block";
      });
  };

  clearHrSearchBtn.onclick = e => {
    e.preventDefault();
    searchHrInput.value = "";
    clearHrSearchBtn.style.display = "none";
    loadEmployees();
  };

  // On page load, show all employees
  loadEmployees();
});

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

const inventoryTableBody = document.querySelector("#inventoryTable tbody");
const searchInput = document.getElementById("searchInput");
const searchBtn = document.getElementById("searchBtn");
const clearSearchBtn = document.getElementById("clearSearchBtn");

function createRow(prod) {
  const tr = document.createElement("tr");
  tr.innerHTML = `
    <td>${prod.item_id}</td>
    <td>${prod.item_name}</td>
    <td>${prod.category}</td>
    <td>${prod.quantity}</td>
    <td>${prod.unit_price}</td>
    <td>${prod.supplier}</td>
    <td>
      <button class="editBtn" data-id="${prod.item_id}">Edit</button>
      <button class="deleteBtn" data-id="${prod.item_id}">Delete</button>
    </td>
  `;
  return tr;
}

function loadProducts(filteredList = null) {
  fetch("/api/inventory")
    .then(res => res.json())
    .then(data => {
      inventoryTableBody.innerHTML = '';
      let list = filteredList || data;
      if (!list || list.length === 0) {
        inventoryTableBody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No products found.</td></tr>';
        return;
      }
      list.forEach(prod => inventoryTableBody.appendChild(createRow(prod)));
      attachRowBtnEvents();
    });
}

searchBtn.onclick = () => {
  const id = searchInput.value.trim();
  if (!id) return alert("Please enter Product ID to search");
  fetch('/api/inventory')
    .then(res => res.json())
    .then(data => {
      const filtered = data.filter(prod => prod.item_id === id);
      inventoryTableBody.innerHTML = '';
      if (!filtered.length) {
        inventoryTableBody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No product found with that ID</td></tr>';
      } else {
        filtered.forEach(prod => inventoryTableBody.appendChild(createRow(prod)));
      }
      clearSearchBtn.style.display = "inline-block";
    });
};

clearSearchBtn.onclick = () => {
  searchInput.value = "";
  clearSearchBtn.style.display = "none";
  loadProducts();
};

loadProducts();

// Attach edit/delete button events implementation follows similarly...


// ---------------- Finance Module -------------------
document.addEventListener("DOMContentLoaded", () => {
  const financeForm = document.getElementById("financeForm");
  const financeTableBody = document.querySelector("#financeTable tbody");
  const resetBtn = document.getElementById("resetBtn");
  const searchInput = document.getElementById("searchTransactionId");
  const submitBtn = document.getElementById("submitBtn");

  let financeData = [];
  let updateMode = false;

  function loadFinanceTransactions() {
    fetch('/api/finance')
      .then(res => res.json())
      .then(data => {
        financeData = data;
        renderTable(data);
      })
      .catch(() => {
        financeTableBody.innerHTML = '<tr><td colspan="7" style="text-align:center;">Failed to load transactions.</td></tr>';
      });
  }

  function renderTable(data) {
    financeTableBody.innerHTML = '';
    if (!data.length) {
      financeTableBody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No transactions found.</td></tr>';
      return;
    }
    data.forEach(txn => {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>${txn.transaction_id}</td>
        <td>${txn.employee_id}</td>
        <td>${txn.type}</td>
        <td>${txn.amount}</td>
        <td>${txn.month}</td>
        <td>${txn.status}</td>
        <td><button class="editBtn primary-btn" data-id="${txn.transaction_id}">Edit</button></td>
      `;
      financeTableBody.appendChild(tr);
    });
    document.querySelectorAll(".editBtn").forEach(btn => {
      btn.onclick = () => {
        const txnId = btn.getAttribute('data-id');
        startEdit(txnId);
      };
    });
  }

  function startEdit(txnId) {
    const txn = financeData.find(t => t.transaction_id === txnId);
    if (!txn) return;
    updateMode = true;
    submitBtn.textContent = 'Update Transaction';
    for (const [key, val] of Object.entries(txn)) {
      if (financeForm.elements[key]) {
        financeForm.elements[key].value = val;
      }
    }
    financeForm.elements['transaction_id'].readOnly = true;
  }

  function resetForm() {
    financeForm.reset();
    updateMode = false;
    submitBtn.textContent = 'Add Transaction';
    financeForm.elements['transaction_id'].readOnly = false;
  }

  financeForm.onsubmit = (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(financeForm));
    const url = '/api/finance';
    const method = updateMode ? 'PUT' : 'POST';
    fetch(url, {
      method: method,
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(data)
    }).then(res => res.json())
      .then(() => {
        loadFinanceTransactions();
        resetForm();
      })
      .catch(() => alert("Error saving transaction. Please try again."));
  };

  resetBtn.onclick = () => {
    resetForm();
  };

  searchInput.oninput = () => {
    const val = searchInput.value.trim().toLowerCase();
    if (!val) {
      renderTable(financeData);
      return;
    }
    const filtered = financeData.filter(txn => txn.transaction_id.toLowerCase().includes(val));
    renderTable(filtered);
  };

  loadFinanceTransactions();
});

// ---------------- Initialization --------------------
document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('hrTable')) loadHR();
  if (document.getElementById('inventoryTable')) loadInventory();
  if (document.getElementById('financeTable')) loadFinance();
});
