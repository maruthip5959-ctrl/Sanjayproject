const hrCtx = document.getElementById('hrChart').getContext('2d');
const tempCtx = document.getElementById('tempChart').getContext('2d');

const hrChart = new Chart(hrCtx, {
    type: 'line',
    data: { labels: [], datasets: [{ label: 'Heart Rate (BPM)', data: [], borderColor: 'red', fill: false }] }
});

const tempChart = new Chart(tempCtx, {
    type: 'line',
    data: { labels: [], datasets: [{ label: 'Temperature (°C)', data: [], borderColor: 'blue', fill: false }] }
});

async function fetchSensorData() {
    try {
        const response = await fetch('http://127.0.0.1:5000/sensor');
        const data = await response.json();

        document.getElementById('hr').innerText = `${data.heart_rate} BPM`;
        document.getElementById('temp').innerText = `${data.temperature} °C`;
        document.getElementById('spo2').innerText = `${data.spo2}%`;
        document.getElementById('stress').innerText = data.stress;
        document.getElementById('movement').innerText = data.movement;

        const emergencyElem = document.getElementById('emergency');
        emergencyElem.innerText = data.emergency;
        emergencyElem.style.color = data.emergency === 'ALERT' ? 'red' : 'green';

        const time = new Date().toLocaleTimeString();
        if (hrChart.data.labels.length > 8) {
            hrChart.data.labels.shift();
            hrChart.data.datasets[0].data.shift();
            tempChart.data.labels.shift();
            tempChart.data.datasets[0].data.shift();
        }

        hrChart.data.labels.push(time);
        hrChart.data.datasets[0].data.push(data.heart_rate);
        hrChart.update();

        tempChart.data.labels.push(time);
        tempChart.data.datasets[0].data.push(data.temperature);
        tempChart.update();

    } catch (err) {
        console.error("Error connecting to backend API:", err);
    }
}

setInterval(fetchSensorData, 6000);
fetchSensorData();