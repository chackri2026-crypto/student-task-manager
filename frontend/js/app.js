const API = "http://127.0.0.1:5000";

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
    msg.innerText = "Invalid login";
  }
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
