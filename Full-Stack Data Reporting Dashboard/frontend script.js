const API_BASE = "http://127.0.0.1:5000";

async function loadData() {
    const res = await fetch(`${API_BASE}/data`);
    const data = await res.json();

    const tableBody = document.querySelector("#data-table tbody");
    tableBody.innerHTML = "";

    data.forEach(item => {
        const row = `
            <tr>
                <td>${item.id}</td>
                <td>${item.name}</td>
                <td>${item.age}</td>
                <td>${item.salary}</td>
            </tr>
        `;
        tableBody.innerHTML += row;
    });
}

async function loadSummary() {
    const res = await fetch(`${API_BASE}/summary`);
    const summary = await res.json();

    document.getElementById("summary").innerText =
        `Total Records: ${summary.total_records}, Avg Salary: ${summary.average_salary.toFixed(2)}`;
}

async function init() {
    await loadSummary();
    await loadData();
}

init();