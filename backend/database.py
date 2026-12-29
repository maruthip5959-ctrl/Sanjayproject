import sqlite3

def init_db():
    conn = sqlite3.connect('autism.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            heart_rate INTEGER,
            temperature REAL,
            spo2 INTEGER,
            stress TEXT,
            movement TEXT,
            emergency TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database created successfully!")