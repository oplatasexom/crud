const recordsTable = document.getElementById("recordsTable");
const createBtn = document.getElementById("createBtn");
const logoutBtn = document.getElementById("logoutBtn");
const recordModal = document.getElementById("recordModal");
const confirmModal = document.getElementById("confirmModal");
const modalTitle = document.getElementById("modalTitle");
const titleInput = document.getElementById("title");
const descriptionInput = document.getElementById("description");
const activeInput = document.getElementById("active");
const cancelModalBtn = document.getElementById("cancelModalBtn");
const saveModalBtn = document.getElementById("saveModalBtn");
const cancelDeleteBtn = document.getElementById("cancelDeleteBtn");
const confirmDeleteBtn = document.getElementById("confirmDeleteBtn");
const toast = document.getElementById("toast");

let editingId = null;
let deletingId = null;

function showToast(message, isError = false) {
  toast.textContent = message;
  toast.style.background = isError ? "#b91c1c" : "#111827";
  toast.style.display = "block";
  setTimeout(() => {
    toast.style.display = "none";
  }, 2800);
}

function openRecordModal(record = null) {
  editingId = record ? record.id : null;
  modalTitle.textContent = editingId ? "Редактировать запись" : "Создать запись";
  titleInput.value = record ? record.title : "";
  descriptionInput.value = record ? record.description : "";
  activeInput.value = record && record.status === "Неактивен" ? "false" : "true";
  recordModal.style.display = "flex";
}

function closeRecordModal() {
  recordModal.style.display = "none";
}

function openConfirmModal(id) {
  deletingId = id;
  confirmModal.style.display = "flex";
}

function closeConfirmModal() {
  deletingId = null;
  confirmModal.style.display = "none";
}

async function api(url, options = {}) {
  const response = await fetch(url, {
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  if (!response.ok) {
    let detail = "Ошибка сети";
    try {
      const body = await response.json();
      detail = body.detail || detail;
    } catch (e) {
      detail = `HTTP ${response.status}`;
    }
    throw new Error(detail);
  }

  if (response.status === 204) {
    return null;
  }
  return response.json();
}

async function loadSession() {
  const session = await api("/auth/session");
  if (!session.authenticated) {
    location.href = "/";
    return;
  }
  const user = session.user;
  document.getElementById("username").textContent = user.name || "Пользователь";
  if (user.avatar) {
    document.getElementById("avatar").src = `https://avatars.yandex.net/get-yapic/${user.avatar}/islands-68`;
  }
}

function renderTable(records) {
  recordsTable.innerHTML = "";
  records.forEach((row) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${row.id}</td>
      <td>${row.title}</td>
      <td>${row.status}</td>
      <td>${row.created_at}</td>
      <td>
        <button class="action-btn" data-action="edit" data-id="${row.id}" title="Редактировать">✏️</button>
        <button class="action-btn" data-action="delete" data-id="${row.id}" title="Удалить">🗑️</button>
      </td>
    `;
    recordsTable.appendChild(tr);
  });
}

async function loadRecords() {
  const data = await api("/api/records");
  renderTable(data);
}

async function saveRecord() {
  const payload = {
    title: titleInput.value.trim(),
    description: descriptionInput.value.trim(),
    active: activeInput.value === "true",
  };

  if (!payload.title) {
    showToast("Название обязательно", true);
    return;
  }

  if (editingId) {
    await api(`/api/records/${editingId}`, {
      method: "PUT",
      body: JSON.stringify(payload),
    });
    showToast("Запись обновлена");
  } else {
    await api("/api/records", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    showToast("Запись создана");
  }

  closeRecordModal();
  await loadRecords();
}

async function deleteRecord() {
  if (!deletingId) {
    return;
  }
  await api(`/api/records/${deletingId}`, { method: "DELETE" });
  showToast("Запись удалена");
  closeConfirmModal();
  await loadRecords();
}

recordsTable.addEventListener("click", async (event) => {
  const target = event.target;
  if (!target.dataset || !target.dataset.action) {
    return;
  }

  const id = Number(target.dataset.id);
  if (target.dataset.action === "delete") {
    openConfirmModal(id);
    return;
  }

  if (target.dataset.action === "edit") {
    const records = await api("/api/records");
    const record = records.find((r) => r.id === id);
    if (!record) {
      showToast("Запись не найдена", true);
      return;
    }
    openRecordModal(record);
  }
});

createBtn.addEventListener("click", () => openRecordModal());
cancelModalBtn.addEventListener("click", closeRecordModal);
saveModalBtn.addEventListener("click", async () => {
  try {
    await saveRecord();
  } catch (error) {
    showToast(error.message, true);
  }
});
cancelDeleteBtn.addEventListener("click", closeConfirmModal);
confirmDeleteBtn.addEventListener("click", async () => {
  try {
    await deleteRecord();
  } catch (error) {
    showToast(error.message, true);
  }
});

logoutBtn.addEventListener("click", async () => {
  await fetch("/auth/logout", { method: "POST", credentials: "include" });
  location.href = "/";
});

(async function init() {
  try {
    await loadSession();
    await loadRecords();
  } catch (error) {
    showToast(error.message, true);
  }
})();
