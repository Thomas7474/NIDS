async function loadDashboard() {

    const response = await fetch("/api/dashboard");

    const data = await response.json();

    document.getElementById("totalPackets").innerHTML =
        data.total_packets;

    document.getElementById("attackPackets").innerHTML =
        data.attack_packets;

    document.getElementById("benignPackets").innerHTML =
        data.benign_packets;

    let table = document.getElementById("predictionTable");

    table.innerHTML = "";

    data.logs.forEach(log => {

        table.innerHTML += `

        <tr>

            <td>${log.timestamp}</td>

            <td>${log.source_ip}</td>

            <td>${log.destination_ip}</td>

            <td>${log.protocol}</td>

            <td>${log.prediction}</td>

            <td>${log.confidence}%</td>

        </tr>

        `;

    });

}

loadDashboard();

setInterval(loadDashboard,3000);