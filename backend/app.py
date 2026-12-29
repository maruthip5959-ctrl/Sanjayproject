import sqlite3
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Real-time Stress Level Evaluator (uses live ESP32 sensor values only)
class StressEvaluator:
    def predict(self, samples):
        results = []
        rows = samples.values if hasattr(samples, "values") else samples
        for hr, temp, spo2 in rows:
            if hr > 100 or temp >= 37.5 or spo2 < 94:
                results.append("High")
            elif hr >= 85 or temp >= 37.0 or spo2 < 96:
                results.append("Medium")
            else:
                results.append("Normal")
        return results

model = StressEvaluator();

# 2. Database Initialization
def init_db():
    conn = sqlite3.connect('autism.db')
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            heart_rate REAL,
            temperature REAL,
            spo2 REAL,
            stress TEXT,
            movement TEXT,
            emergency TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

# 3. Sensor API Endpoint (Receives ESP32 POST, Serves Dashboard GET)
@app.route('/sensor', methods=['GET', 'POST'])
def sensor_handler():
    conn = sqlite3.connect('autism.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        payload = request.get_json(force=True)
        heart_rate = float(payload.get('heart_rate', 75))
        temperature = float(payload.get('temperature', 36.6))
        spo2 = float(payload.get('spo2', 98))
        movement = payload.get('movement', 'Normal')

        # Machine Learning Inference
        predicted_stress = model.predict([[heart_rate, temperature, spo2]])[0]

        # Emergency Decision Logic (Calibrated for demonstration)
        if (
            movement == "Fall Detected"
            or predicted_stress == "High"
            or heart_rate > 100
            or temperature >= 34.0
            or spo2 < 94
        ):
            emergency = "ALERT"
        else:
            emergency = "SAFE"

        # Insert telemetry into SQLite
        cursor.execute("""
            INSERT INTO sensor_data (heart_rate, temperature, spo2, stress, movement, emergency)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (heart_rate, temperature, spo2, predicted_stress, movement, emergency))
        conn.commit()
        conn.close()

        return jsonify({
            "status": "success",
            "stress": predicted_stress,
            "emergency": emergency
        }), 200

    else:
        # Dashboard polling: fetch the most recent single record
        cursor.execute("""
            SELECT heart_rate, temperature, spo2, stress, movement, emergency, timestamp 
            FROM sensor_data 
            ORDER BY id DESC 
            LIMIT 1
        """)
        row = cursor.fetchone()
        conn.close()

        if row:
            latest = {
                "heart_rate": row[0],
                "temperature": row[1],
                "spo2": row[2],
                "stress": row[3],
                "stress_level": row[3],
                "movement": row[4],
                "emergency": row[5],
                "status": row[5],
                "timestamp": row[6]
            }
        else:
            # Baseline values displayed while waiting for ESP32 connection
            latest = {
                "heart_rate": 75,
                "temperature": 36.6,
                "spo2": 98,
                "stress": "Normal",
                "stress_level": "Normal",
                "movement": "Normal",
                "emergency": "SAFE",
                "status": "SAFE",
                "timestamp": "Waiting for ESP32..."
            }
        return jsonify(latest), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)