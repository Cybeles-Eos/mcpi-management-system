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
