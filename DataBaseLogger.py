import serial
import sqlite3
import time
import os
from datetime import datetime

#db_path = "people_counter.db"
#if os.path.exists(db_path):
#    os.remove(db_path)
#    print("Deleted DB:", os.path.abspath(db_path))
#


ARDUINO_1_PORT = "COM5"   
ARDUINO_2_PORT = "COM3"   
BAUD_RATE = 9600

def open_port(port):
    try:
        return serial.Serial(port, BAUD_RATE, timeout=1)
    except Exception as e:
        print(f"✗ {port}: {e}")
        return None

ser1 = open_port(ARDUINO_1_PORT)
ser2 = open_port(ARDUINO_2_PORT)

if not ser1 and not ser2:
    print("✗ No Arduino connected.")
    raise SystemExit

time.sleep(2)
if ser1: ser1.reset_input_buffer()
if ser2: ser2.reset_input_buffer()

conn = sqlite3.connect("people_counter.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS movement_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event TEXT,
    count INTEGER,
    distance REAL,
    sensor_name TEXT,
    timestamp TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS light_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    light TEXT,
    timestamp TEXT
)
""")

conn.commit()
print("Listening...")

try:
    while True:

        if ser1 and ser1.in_waiting:
            raw = ser1.readline().decode(errors="ignore").strip()

            if not raw or "Type" in raw:
                continue

            parts = raw.split('\t')
            if len(parts) != 4:
                continue

            event, count, distance, sensor = parts

            try:
                count = int(count)
                distance = float(distance)
            except ValueError:
                continue

            ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute("""
                INSERT INTO movement_log
                (event, count, distance, sensor_name, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (event, count, distance, sensor, ts))
            conn.commit()

            print(f"[A1] {event} | Count={count} | {sensor} | {distance}cm")

        if ser2 and ser2.in_waiting:
            raw = ser2.readline().decode(errors="ignore").strip().lower()

            if "on" in raw:
                state = "Light on"
            elif "off" in raw:
                state = "Light off"
            else:
                continue

            ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute(
                "INSERT INTO light_log (light, timestamp) VALUES (?, ?)",
                (state, ts)
            )
            conn.commit()

            print(f"[A2] {state}")

        time.sleep(0.01)

except KeyboardInterrupt:   
    print("Stopping...")

finally:
    if ser1: ser1.close()
    if ser2: ser2.close()
    conn.close()
