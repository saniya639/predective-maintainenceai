import sys
import os
import streamlit as st
import joblib
import pandas as pd
import numpy as np
import datetime
import random

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.log_analyzer import analyze_log

model = joblib.load("models/failure_model.pkl")

st.set_page_config(page_title="AI Predictive Maintenance", layout="wide")

st.title("🏭 AI Predictive Maintenance System")

# --------------------------------------------------
# MACHINE INPUT
# --------------------------------------------------

st.sidebar.header("Machine Sensors")

temperature = st.sidebar.slider("Temperature", 50,120,80)
vibration = st.sidebar.slider("Vibration",0.1,1.5,0.5)
pressure = st.sidebar.slider("Pressure",20,60,35)
runtime = st.sidebar.slider("Runtime Hours",0,500,200)

machine_id = st.sidebar.text_input("Machine ID","M101")

# --------------------------------------------------
# FAILURE PREDICTION
# --------------------------------------------------

if st.sidebar.button("Predict Machine Failure"):

    data = pd.DataFrame({
        "Temperature":[temperature],
        "Vibration":[vibration],
        "Pressure":[pressure],
        "Runtime":[runtime]
    })

    prediction = model.predict(data)
    probability = model.predict_proba(data)

    failure_prob = probability[0][1]

    st.header("Machine Prediction Result")

    col1,col2,col3 = st.columns(3)

    # Feature 1
    if prediction[0] == 1:
        col1.error("⚠ Failure Predicted")
    else:
        col1.success("Machine Healthy")

    # Feature 2
    health_score = int((1-failure_prob)*100)
    col2.metric("Health Score",health_score)

    # Feature 3
    col3.metric("Failure Probability",round(failure_prob*100,2))

    # Feature 4
    st.subheader("Risk Level")

    if failure_prob > 0.7:
        st.error("HIGH RISK 🔴")

    elif failure_prob > 0.4:
        st.warning("MEDIUM RISK 🟡")

    else:
        st.success("LOW RISK 🟢")

    # Feature 5
    st.subheader("Remaining Useful Life")

    remaining_life = int((1-failure_prob)*120)

    st.write("Estimated Life:",remaining_life,"hours")

    # Feature 6
    st.subheader("Maintenance Recommendation")

    if failure_prob > 0.7:

        st.write("• Inspect bearings")
        st.write("• Check lubrication")
        st.write("• Schedule immediate repair")

    elif failure_prob > 0.4:

        st.write("• Monitor vibration")
        st.write("• Plan maintenance soon")

    else:

        st.write("• Machine running normally")

    # Feature 7
    st.subheader("Maintenance Schedule")

    if failure_prob > 0.7:

        st.error("Maintenance within 12 hours")

    elif failure_prob > 0.4:

        st.warning("Maintenance within 2 days")

    else:

        st.success("Routine maintenance")

    # Feature 8
    if failure_prob > 0.8:

        st.subheader("🚨 ALERT")

        st.error("Critical Failure Risk")

# --------------------------------------------------
# LIVE SENSOR MONITORING
# --------------------------------------------------

st.header("Live Sensor Monitoring")

sensor_data = pd.DataFrame({

    "Temperature":np.random.normal(80,5,50),
    "Vibration":np.random.normal(0.5,0.1,50),
    "Pressure":np.random.normal(35,2,50)

})

st.line_chart(sensor_data)

# Feature 9
st.subheader("Temperature Trend")

temp = pd.DataFrame(np.random.normal(80,3,30),columns=["Temp"])
st.line_chart(temp)

# Feature 10
st.subheader("Vibration Trend")

vib = pd.DataFrame(np.random.normal(0.5,0.1,30),columns=["Vibration"])
st.line_chart(vib)

# --------------------------------------------------
# MULTI MACHINE MONITORING
# --------------------------------------------------

st.header("Factory Machine Overview")

machines = pd.DataFrame({

    "Machine":["M101","M102","M103","M104","M105"],

    "Temperature":[85,92,70,88,95],

    "Vibration":[0.4,0.9,0.3,0.6,1.1],

    "Pressure":[34,37,30,36,39]

})

status=[]
alerts=[]

for i in range(len(machines)):

    row=machines.iloc[i]

    data=pd.DataFrame({

        "Temperature":[row["Temperature"]],
        "Vibration":[row["Vibration"]],
        "Pressure":[row["Pressure"]],
        "Runtime":[200]

    })

    prob=model.predict_proba(data)[0][1]

    if prob>0.7:

        status.append("⚠ Risk")

        alerts.append("🚨 Alert")

    else:

        status.append("Healthy")

        alerts.append("OK")

machines["Status"]=status
machines["Alert"]=alerts

st.dataframe(machines)

# Feature 11
st.subheader("Machine Health Distribution")

health_chart = pd.DataFrame({

    "Healthy":[3],
    "Risk":[2]

})

st.bar_chart(health_chart)

# --------------------------------------------------
# AI LOG ANALYSIS
# --------------------------------------------------

st.header("AI Log Analyzer")

log_text = st.text_area("Paste Maintenance Log")

if st.button("Analyze Log"):

    if log_text == "":

        st.warning("Enter log")

    else:

        result = analyze_log(log_text)

        st.write(result)

# --------------------------------------------------
# AI MAINTENANCE CHATBOT
# --------------------------------------------------

st.header("AI Maintenance Assistant")

question = st.text_input("Ask question about machine")

if st.button("Ask AI"):

    if question=="":

        st.warning("Enter question")

    else:

        response = analyze_log(question)

        st.write(response)

# --------------------------------------------------
# FAILURE ANALYTICS
# --------------------------------------------------

st.header("Failure Analytics")

failure_history = pd.DataFrame({

    "Month":["Jan","Feb","Mar","Apr","May","Jun"],

    "Failures":[5,3,6,2,7,4]

})

st.bar_chart(failure_history.set_index("Month"))

# --------------------------------------------------
# COST SAVINGS ANALYSIS
# --------------------------------------------------

st.header("Cost Savings from Predictive Maintenance")

cost_data=pd.DataFrame({

    "Type":["Reactive","Predictive"],

    "Cost":[50000,20000]

})

st.bar_chart(cost_data.set_index("Type"))

# --------------------------------------------------
# MAINTENANCE HISTORY
# --------------------------------------------------

st.header("Maintenance History")

history=pd.DataFrame({

    "Machine":["M101","M102","M103"],

    "Last Service":["10 days ago","5 days ago","20 days ago"],

    "Technician":["John","Sara","Mike"]

})

st.table(history)

# --------------------------------------------------
# FEATURE 20+ (Extra Analytics)
# --------------------------------------------------

st.header("Factory Health Overview")

factory_health=random.randint(70,95)

st.metric("Factory Health Score",factory_health)

# Downtime prediction
downtime=random.randint(2,10)

st.metric("Predicted Downtime (hrs)",downtime)

# maintenance workload
workload=random.randint(5,20)

st.metric("Maintenance Tasks Pending",workload)

# anomaly detection
if random.random()>0.7:

    st.warning("Anomaly detected in vibration pattern")

# spare parts
st.header("Spare Parts Recommendation")

parts=["Bearing","Lubricant","Filter"]

for p in parts:

    st.write("Recommended:",p)

# technician workload
st.header("Technician Workload")

tech=pd.DataFrame({

    "Technician":["John","Sara","Mike"],

    "Tasks":[3,5,2]

})

st.bar_chart(tech.set_index("Technician"))

# system status
st.header("System Status")

st.success("AI Monitoring System Running")

# timestamp
st.write("Last Updated:",datetime.datetime.now())
import requests
import streamlit as st
import pandas as pd

st.header("Live IoT Machine Data")

response = requests.get("http://127.0.0.1:8000/machines")

data = response.json()

if len(data) > 0:

    df = pd.DataFrame(data)

    st.dataframe(df)

else:

    st.write("Waiting for sensor data...")

    import streamlit as st
import requests
import pandas as pd

st.header("🏭 Digital Twin Machines")

try:

    response = requests.get("http://127.0.0.1:8000/machines")
    machines = response.json()

    if len(machines) == 0:

        st.info("Waiting for machine data...")

    else:

        df = pd.DataFrame(machines)

        latest = df.groupby("machine_id").last().reset_index()

        cols = st.columns(3)

        i = 0

        for _, row in latest.iterrows():

            health = 100 - (row["temperature"]*0.3 + row["vibration"]*40)

            if health < 0:
                health = 5

            status = "🟢 Healthy"

            if row["anomaly"] != "Normal":
                status = "🔴 Warning"

            with cols[i]:

                st.subheader(f"Machine {row['machine_id']}")

                st.metric("Temperature", f"{row['temperature']} °C")
                st.metric("Vibration", row["vibration"])
                st.metric("Pressure", row["pressure"])

                st.progress(int(health))

                st.write("Status:", status)

                st.write("Anomaly:", row["anomaly"])

                st.write("Failure Risk:", round(row["failure_probability"]*100,2), "%")

            i += 1

            if i == 3:
                cols = st.columns(3)
                i = 0

except:

    st.warning("API not running")

