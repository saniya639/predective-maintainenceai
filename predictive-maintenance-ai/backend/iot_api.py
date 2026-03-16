from fastapi import FastAPI
import pandas as pd
import joblib

from backend.root_cause import find_root_cause
from backend.maintenance_optimizer import schedule_maintenance
from backend.spare_parts import predict_spare_parts

app = FastAPI()

model = joblib.load("models/failure_model.pkl")

sensor_database = []


@app.post("/sensor_data")
def receive_sensor_data(data: dict):

    sensor_database.append(data)

    df = pd.DataFrame({
        "Temperature": [data["temperature"]],
        "Vibration": [data["vibration"]],
        "Pressure": [data["pressure"]],
        "Runtime": [data["runtime"]]
    })

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    # Root Cause Analysis
    root = find_root_cause(
        data["temperature"],
        data["vibration"],
        data["pressure"]
    )

    # Maintenance Scheduling
    schedule = schedule_maintenance(
        data["machine_id"],
        probability,
        root["cause"]
    )

    result = {
        "machine_id": data["machine_id"],
        "prediction": int(prediction),
        "failure_probability": float(probability),
        "root_cause": root["cause"],
        "issue": root["issue"],
        "solution": root["solution"],
        "maintenance": schedule
    }

    # Store results
    data["prediction"] = result["prediction"]
    data["failure_probability"] = result["failure_probability"]
    data["root_cause"] = result["root_cause"]
    data["maintenance"] = schedule

    return result


@app.get("/machines")
def get_machine_data():
    return sensor_database


@app.get("/spare_parts_prediction")
def spare_parts_prediction():

    prediction = predict_spare_parts(sensor_database)

    return {
        "spare_parts_prediction": prediction
    }
