import time
import random
import pandas as pd
import requests
from datetime import datetime

# -------------------------------------
# Machine list
# -------------------------------------

machines = [
    "M101",
    "M102",
    "M103",
    "M104",
    "M105"
]

# -------------------------------------
# Sensor Data Generator
# -------------------------------------

def generate_sensor_data(machine_id):

    temperature = round(random.uniform(60, 110), 2)
    vibration = round(random.uniform(0.2, 1.2), 2)
    pressure = round(random.uniform(25, 50), 2)
    runtime = random.randint(100, 500)

    sensor_data = {
        "machine_id": machine_id,
        "temperature": temperature,
        "vibration": vibration,
        "pressure": pressure,
        "runtime": runtime,
        "timestamp": str(datetime.now())
    }

    return sensor_data


# -------------------------------------
# Anomaly Detection (Advanced Feature)
# -------------------------------------

def detect_anomaly(data):

    if data["temperature"] > 100:
        return "Overheating"

    if data["vibration"] > 0.9:
        return "High Vibration"

    if data["pressure"] > 45:
        return "Pressure Spike"

    return "Normal"


# -------------------------------------
# Send Data to Backend API
# -------------------------------------

API_URL = "http://127.0.0.1:8000/sensor_data"

def send_to_api(data):

    try:
        response = requests.post(API_URL, json=data)
        print("Data Sent:", response.status_code)

    except:
        print("API not running, storing locally")


# -------------------------------------
# Continuous Sensor Streaming
# -------------------------------------

def start_simulation():

    print("Starting IoT Sensor Simulation...")

    while True:

        for machine in machines:

            data = generate_sensor_data(machine)

            anomaly = detect_anomaly(data)

            data["anomaly"] = anomaly

            print(data)

            send_to_api(data)

        time.sleep(5)


if __name__ == "__main__":
    start_simulation()
