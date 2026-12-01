// ask before deleting
document.querySelectorAll("form.delete").forEach((form) => {
  form.addEventListener("submit", (event) => {
    if (!confirm("Delete this task?")) event.preventDefault();
  });
});

// task counts on the list page
const stats = document.querySelector("[data-stats]");
if (stats) {
  const rows = document.querySelectorAll(".tasks .grow").length;
  const done = document.querySelectorAll(".tasks .grow.done").length;
  stats.querySelector('[data-stat="open"]').textContent = rows - done;
  stats.querySelector('[data-stat="done"]').textContent = done;
}

// character count on the add page
const title = document.getElementById("title");
if (title) {
  title.focus();
  title.addEventListener("input", () => {
    document.getElementById("count").textContent = `${title.value.length} / 200`;
  });
}
