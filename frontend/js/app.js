const API = "http://127.0.0.1:5000";

// Redirect to login if not logged in
if (window.location.pathname.includes("dashboard.html")) {
  if (!localStorage.getItem("userId")) {
    window.location = "login.html";
  }
}

let userId = localStorage.getItem("userId");

// ---------- LOGIN ----------
async function login() {
  let res = await fetch(`${API}/login`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      email: email.value,
      password: password.value
    })
  });

  let data = await res.json();

  if (data.id) {
    localStorage.setItem("userId", data.id);
    window.location = "dashboard.html";
  } else {
    msg.innerText = "User not found. Please register.";
    showRegister();   // 🔥 hide login, show register
  }
}

// ---------- REGISTER ----------
async function register() {
  console.log("Register button clicked"); // debug log

  let res = await fetch(`${API}/register`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      name: document.getElementById("name").value,
      email: document.getElementById("regEmail").value,
      password: document.getElementById("regPassword").value
    })
  });

  let data = await res.json();

  alert(data.message || data.error);

  // after successful register → go back to login
  showLogin();
}

// ---------- LOAD TASKS ----------
async function loadTasks() {
  let res = await fetch(`${API}/tasks/${userId}`);
  let tasks = await res.json();

  taskList.innerHTML = "";

  tasks.forEach(t => {
    taskList.innerHTML += `
      <li>
        ${t.title} - ${t.status}
        <button onclick="completeTask(${t.id})">Done</button>
        <button onclick="deleteTask(${t.id})">Delete</button>
      </li>`;
  });
}

// ---------- ADD TASK ----------
async function addTask() {
  await fetch(`${API}/tasks`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      title: title.value,
      description: desc.value,
      user_id: userId
    })
  });

  loadTasks();
}

// ---------- COMPLETE TASK ----------
async function completeTask(id) {
  await fetch(`${API}/tasks/${id}`, {
    method: "PUT",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({status: "COMPLETED"})
  });

  loadTasks();
}

// ---------- DELETE TASK ----------
async function deleteTask(id) {
  await fetch(`${API}/tasks/${id}`, {method: "DELETE"});
  loadTasks();
}

if (taskList) loadTasks();

// ---------- LOGOUT ----------
function logout() {
  localStorage.removeItem("userId");
  window.location = "login.html";
}

function showRegister() {
  document.getElementById("loginBox").style.display = "none";
  document.getElementById("registerBox").style.display = "block";
}

function showLogin() {
  document.getElementById("registerBox").style.display = "none";
  document.getElementById("loginBox").style.display = "block";
  msg.innerText = "";
}

