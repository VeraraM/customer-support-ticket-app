async function updateTicketCount() {
    const status = document.getElementById("ticket-status").value;
    const response = await fetch("/api/ticket-count?status=" + status);
    const data = await response.json();
    document.getElementById("ticket-count").textContent = data.count;
}