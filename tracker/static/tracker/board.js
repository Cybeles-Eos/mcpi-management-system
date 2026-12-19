"use strict";
const token = document.querySelector("[name=csrfmiddlewaretoken]").value;
document.querySelectorAll(".card").forEach((card) => {
    card.draggable = true;
    card.addEventListener("dragstart", (e) => {
        e.dataTransfer.setData("text/plain", card.dataset.id);
    });
});
document.querySelectorAll(".column").forEach((column) => {
    column.addEventListener("dragover", (e) => e.preventDefault());
    column.addEventListener("drop", async (e) => {
        e.preventDefault();
        const id = e.dataTransfer.getData("text/plain");
        const response = await fetch(`/tasks/${id}/move/`, {
            method: "POST",
            headers: { "X-CSRFToken": token },
            body: new URLSearchParams({ status: column.dataset.status }),
        });
        if (response.ok)
            location.reload();
        else
            alert("Could not move the task.");
    });
});
document.querySelectorAll(".card").forEach((card) => {
    card.addEventListener("dragstart", () => card.classList.add("dragging"));
    card.addEventListener("dragend", () => card.classList.remove("dragging"));
});
document.querySelectorAll(".column").forEach((column) => {
    column.addEventListener("dragenter", () => column.classList.add("drag-over"));
    column.addEventListener("dragleave", (e) => {
        if (!column.contains(e.relatedTarget))
            column.classList.remove("drag-over");
    });
    column.addEventListener("drop", () => column.classList.remove("drag-over"));
});
const taskModal = document.querySelector("#task-modal");
document.querySelector("#new-task-btn")?.addEventListener("click", () => taskModal?.showModal());
taskModal?.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", () => taskModal.close()));
taskModal?.addEventListener("click", (e) => {
    if (e.target === taskModal)
        taskModal.close();
});
const detailModal = document.querySelector("#detail-modal");
const detailBody = document.querySelector("#detail-body");
async function loadDetail(url, options) {
    const response = await fetch(url, options);
    if (!response.ok) {
        alert("Could not load the task.");
        return;
    }
    detailBody.innerHTML = await response.text();
    if (!detailModal.open)
        detailModal.showModal();
}
document.querySelectorAll(".card").forEach((card) => {
    card.addEventListener("click", (e) => {
        e.preventDefault();
        loadDetail(`/tasks/${card.dataset.id}/modal/`);
    });
});
document
    .querySelectorAll(".filters select, .filters input")
    .forEach((el) => el.addEventListener("change", () => el.form.submit()));
detailModal?.addEventListener("submit", (e) => {
    e.preventDefault();
    const form = e.target;
    loadDetail(form.action, {
        method: "POST",
        headers: { "X-CSRFToken": token },
        body: new FormData(form),
    });
});
detailModal?.addEventListener("click", (e) => {
    const target = e.target;
    if (target === detailModal || target.closest("[data-close]"))
        detailModal.close();
});
