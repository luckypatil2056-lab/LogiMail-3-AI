let charts = {};

document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
    document.getElementById("emailForm")?.addEventListener("submit", submitEmail);
    document.getElementById("uploadForm")?.addEventListener("submit", uploadEmail);
});

async function loadDashboard() {
    const response = await fetch("/dashboard/stats");
    if (!response.ok) return showMessage("Unable to load dashboard statistics.", "danger");
    const data = await response.json();
    setText("totalEmails", data.total_emails);
    setText("criticalHigh", data.critical_high);
    setText("complaints", data.complaints);
    setText("awaitingAction", data.awaiting_action);
    setText("averageConfidence", `${data.average_confidence}%`);
    drawChart("categoryChart", "bar", data.category_distribution);
    drawChart("priorityChart", "doughnut", data.priority_distribution);
    drawChart("sentimentChart", "doughnut", data.sentiment_distribution);
    drawChart("statusChart", "bar", data.status_distribution);
    renderRecent(data.recent_emails);
}

async function submitEmail(event) {
    event.preventDefault();
    const button = document.getElementById("processButton");
    button.disabled = true;
    button.textContent = "Analyzing...";
    try {
        const payload = {
            customer_name: document.getElementById("customerName").value || null,
            subject: document.getElementById("subject").value,
            email_body: document.getElementById("emailBody").value,
        };
        const response = await fetch("/emails", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload),
        });
        const data = await response.json();
        if (!response.ok) throw new Error(formatApiError(data));
        showMessage(`Email analyzed as ${data.category}. Opening the result...`, "success");
        document.getElementById("emailForm").reset();
        await loadDashboard();
        window.setTimeout(() => window.location.href = `/dashboard/email/${data.id}`, 500);
    } catch (error) {
        showMessage(error.message, "danger");
    } finally {
        button.disabled = false;
        button.textContent = "Analyze and save email";
    }
}

async function uploadEmail(event) {
    event.preventDefault();
    const file = document.getElementById("txtFile").files[0];
    if (!file) return showMessage("Select a .txt file first.", "warning");

    const button = document.getElementById("uploadButton");
    button.disabled = true;
    button.textContent = "Uploading and analyzing...";

    const form = new FormData();
    form.append("file", file);
    const customer = document.getElementById("uploadCustomerName").value.trim();
    const subject = document.getElementById("uploadSubject").value.trim();
    if (customer) form.append("customer_name", customer);
    if (subject) form.append("subject", subject);

    try {
        const response = await fetch("/emails/upload", {method: "POST", body: form});
        const data = await response.json();
        if (!response.ok) throw new Error(formatApiError(data));
        showMessage(`Uploaded email analyzed as ${data.category}.`, "success");
        document.getElementById("uploadForm").reset();
        await loadDashboard();
        window.setTimeout(() => window.location.href = `/dashboard/email/${data.id}`, 500);
    } catch (error) {
        showMessage(error.message, "danger");
    } finally {
        button.disabled = false;
        button.textContent = "Upload and analyze";
    }
}

function drawChart(id, type, values) {
    const canvas = document.getElementById(id);
    if (!canvas || typeof Chart === "undefined") return;
    if (charts[id]) charts[id].destroy();
    charts[id] = new Chart(canvas, {
        type,
        data: {
            labels: Object.keys(values),
            datasets: [{label: "Emails", data: Object.values(values), borderWidth: 1}],
        },
        options: {responsive: true, maintainAspectRatio: false, plugins: {legend: {display: type === "doughnut"}}},
    });
}

function renderRecent(emails) {
    const tbody = document.getElementById("recentEmailRows");
    if (!emails.length) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">No emails processed yet.</td></tr>';
        return;
    }
    tbody.innerHTML = emails.map(email => `
        <tr>
            <td>${formatDate(email.created_at)}</td>
            <td class="subject-cell"><div class="subject-line">${escapeHtml(email.subject)}</div><div class="customer-line">${escapeHtml(email.customer_name || "Unknown customer")}</div></td>
            <td>${escapeHtml(email.category)}</td>
            <td><span class="badge priority-${email.priority.toLowerCase()}">${escapeHtml(email.priority)}</span></td>
            <td>${escapeHtml(email.status)}</td>
            <td><a class="btn btn-sm btn-outline-primary" href="/dashboard/email/${email.id}">Review</a></td>
        </tr>`).join("");
}

function setText(id, value) { const el = document.getElementById(id); if (el) el.textContent = value; }
function showMessage(message, type) { document.getElementById("formMessage").innerHTML = `<div class="alert alert-${type}">${escapeHtml(message)}</div>`; }
function formatDate(value) { return value ? new Date(value).toLocaleString() : "-"; }
function formatApiError(data) { return Array.isArray(data.detail) ? data.detail.map(item => item.msg).join(", ") : (data.detail || "Request failed"); }
function escapeHtml(value) { return String(value ?? "").replace(/[&<>'"]/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;","'":"&#39;",'"':"&quot;"}[char])); }
