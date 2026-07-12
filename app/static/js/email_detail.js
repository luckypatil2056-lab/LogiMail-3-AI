document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("statusSelect")?.addEventListener("change", updateStatus);
    document.getElementById("saveReply")?.addEventListener("click", saveReply);
});

async function updateStatus(event) {
    const id = event.target.dataset.emailId;
    const response = await fetch(`/emails/${id}/status`, {
        method: "PATCH",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({status: event.target.value}),
    });
    if (!response.ok) alert("Could not update the workflow status.");
}

async function saveReply(event) {
    const button = event.target;
    button.disabled = true;
    const message = document.getElementById("replyMessage");
    try {
        const response = await fetch(`/emails/${button.dataset.emailId}/reply`, {
            method: "PATCH",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({auto_reply: document.getElementById("replyText").value}),
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "Could not save reply");
        message.innerHTML = '<div class="alert alert-success py-2">Reply saved.</div>';
    } catch (error) {
        message.innerHTML = `<div class="alert alert-danger py-2">${escapeHtml(error.message)}</div>`;
    } finally {
        button.disabled = false;
    }
}
function escapeHtml(value) { return String(value ?? "").replace(/[&<>'"]/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;","'":"&#39;",'"':"&quot;"}[char])); }
