const token = document.querySelector<HTMLInputElement>("[name=csrfmiddlewaretoken]")!.value;

document.querySelectorAll<HTMLElement>(".card").forEach((card) => {
  card.draggable = true;
  card.addEventListener("dragstart", (e) => {
    e.dataTransfer!.setData("text/plain", card.dataset.id!);
  });
});

document.querySelectorAll<HTMLElement>(".column").forEach((column) => {
  column.addEventListener("dragover", (e) => e.preventDefault());
  column.addEventListener("drop", async (e) => {
    e.preventDefault();
    const id = e.dataTransfer!.getData("text/plain");
    const response = await fetch(`/tasks/${id}/move/`, {
      method: "POST",
      headers: { "X-CSRFToken": token },
      body: new URLSearchParams({ status: column.dataset.status! }),
    });
    if (response.ok) location.reload();
    else alert("Could not move the task.");
  });
});

document.querySelectorAll<HTMLElement>(".card").forEach((card) => {
  card.addEventListener("dragstart", () => 
    card.classList.add("dragging"));
  card.addEventListener("dragend", () => 
    card.classList.remove("dragging"));
});

document.querySelectorAll<HTMLElement>(".column").forEach((column) => {
  column.addEventListener("dragenter", () => 
    column.classList.add("drag-over"));
  column.addEventListener("dragleave", (e) => {
    if (!column.contains(e.relatedTarget as Node)) 
      column.classList.remove("drag-over");
  });
  column.addEventListener("drop", () => 
    column.classList.remove("drag-over"));
});

const taskModal = document.querySelector<HTMLDialogElement>("#task-modal");
document.querySelector("#new-task-btn")?.addEventListener("click", () => taskModal?.showModal());
taskModal?.querySelectorAll("[data-close]").forEach((b) =>
  b.addEventListener("click", () => taskModal.close())
);
taskModal?.addEventListener("click", (e) => {
  if (e.target === taskModal) taskModal.close();
});