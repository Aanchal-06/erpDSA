// ======= script.js =======

// This script manages login, logout, and simple data fetching for each module

document.addEventListener("DOMContentLoaded", () => {
  // Handle login
  const loginBtn = document.getElementById("loginBtn");
  if (loginBtn) {
    loginBtn.addEventListener("click", (e) => {
      e.preventDefault();

      // For now accept any values as valid credentials
      const username = document.getElementById("username").value.trim();
      const password = document.getElementById("password").value.trim();

      if (username && password) {
        localStorage.setItem("loggedIn", "true");
        window.location.href = "index.html"; // redirect to dashboard
      } else {
        document.getElementById("errorMsg").textContent =
          "Please enter username and password.";
      }
    });
  }

  // Redirect to login if not logged in
  if (
    !localStorage.getItem("loggedIn") &&
    !window.location.href.includes("login.html")
  ) {
    window.location.href = "login.html";
  }

  // Logout
  const logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", () => {
      localStorage.removeItem("loggedIn");
      window.location.href = "login.html";
    });
  }

  // Example: Load data dynamically for each module
  const page = window.location.pathname;
  if (page.includes("hr")) {
    fetch("/api/hr")
      .then((res) => res.json())
      .then((data) => console.log("HR data:", data));
  } else if (page.includes("inventory")) {
    fetch("/api/inventory")
      .then((res) => res.json())
      .then((data) => console.log("Inventory data:", data));
  } else if (page.includes("finance")) {
    fetch("/api/finance")
      .then((res) => res.json())
      .then((data) => console.log("Finance data:", data));
  }
});

// Fetch and display Inventory Data
if (window.location.pathname.includes("inventory")) {
  fetch("/api/inventory")
    .then(response => response.json())
    .then(data => {
      const tableBody = document.querySelector("#inventoryTable tbody");
      tableBody.innerHTML = ""; // Clear any previous data
      for (const id in data) {
        const item = data[id];
        const row = `
          <tr>
            <td>${id}</td>
            <td>${item.name}</td>
            <td>${item.category}</td>
            <td>${item.quantity}</td>
            <td>${item.price}</td>
          </tr>`;
        tableBody.innerHTML += row;
      }
    })
    .catch(err => console.error("Error loading inventory:", err));
}
