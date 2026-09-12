const form = document.querySelector("#task-form");
const titleInput = document.querySelector("#task-title");
const status = document.querySelector("#form-status");
const taskList = document.querySelector("#task-list");
const tasks = [];

function renderTasks() {
  taskList.replaceChildren(...tasks.map((task) => {
    const item = document.createElement("li");
    item.textContent = task.title;
    return item;
  }));
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!titleInput.reportValidity()) return;

  const title = titleInput.value.trim();
  if (!title) {
    status.textContent = "Enter a non-empty task title.";
    titleInput.focus();
    return;
  }

  tasks.push({ id: tasks.length + 1, title });
  renderTasks();
  status.textContent = `Added ${tasks.length} task.`;
  form.reset();
  titleInput.focus();
});

renderTasks();
