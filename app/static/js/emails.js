let debounceTimer;

document.addEventListener("DOMContentLoaded", () => {
    const controls = ["categoryFilter", "priorityFilter", "sentimentFilter", "statusFilter", "dateFrom", "dateTo"];
    controls.forEach(id => document.getElementById(id)?.addEventListener("change", loadEmails));
    document.getElementById("searchBox")?.addEventListener("input", () => { clearTimeout(debounceTimer); debounceTimer = setTimeout(loadEmails, 250); });
    document.getElementById("clearFilters")?.addEventListener("click", clearFilters);
    loadEmails();
});

function currentParams() {
    const params = new URLSearchParams();
    const fields = {
        q: "searchBox", category: "categoryFilter", priority: "priorityFilter",
        sentiment: "sentimentFilter", status: "statusFilter", date_from: "dateFrom", date_to: "dateTo",
    };
    Object.entries(fields).forEach(([key, id]) => { const value = document.getElementById(id)?.value.trim(); if (value) params.set(key, value); });
    return params;
}

async function loadEmails() {
    const params = currentParams();
    const exportButton = document.getElementById("exportButton");
    exportButton.href = `/emails/export?${params.toString()}`;
    const response = await fetch(`/emails/search?${params.toString()}`);
    const data = await response.json();
    if (!response.ok) return renderError(data.detail || "Unable to load emails");
    renderEmails(data);
}

function renderEmails(emails) {
    const tbody = document.getElementById("emailRows");
    if (!emails.length) {
        tbody.innerHTML = '<tr><td colspan="8" class="text-center text-muted py-5">No matching emails found.</td></tr>';
        return;
    }
    tbody.innerHTML = emails.map(email => `
        <tr>
            <td class="ps-4 text-nowrap">${formatDate(email.created_at)}</td>
            <td class="subject-cell"><div class="subject-line">${escapeHtml(email.subject)}</div><div class="customer-line">${escapeHtml(email.customer_name || "Unknown customer")}</div></td>
            <td>${escapeHtml(email.category)}</td>
            <td><span class="badge priority-${email.priority.toLowerCase()}">${escapeHtml(email.priority)}</span></td>
            <td>${escapeHtml(email.sentiment)}</td>
            <td>${escapeHtml(email.status)}</td>
            <td>${Math.round(email.confidence_score * 100)}%</td>
            <td class="pe-4"><a class="btn btn-sm btn-outline-primary" href="/dashboard/email/${email.id}">Review</a></td>
        </tr>`).join("");
}

function clearFilters() {
    ["searchBox", "categoryFilter", "priorityFilter", "sentimentFilter", "statusFilter", "dateFrom", "dateTo"].forEach(id => document.getElementById(id).value = "");
    loadEmails();
}
function renderError(message) { document.getElementById("emailRows").innerHTML = `<tr><td colspan="8" class="text-center text-danger py-5">${escapeHtml(message)}</td></tr>`; }
function formatDate(value) { return value ? new Date(value).toLocaleDateString() : "-"; }
function escapeHtml(value) { return String(value ?? "").replace(/[&<>'"]/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;","'":"&#39;",'"':"&quot;"}[char])); }
