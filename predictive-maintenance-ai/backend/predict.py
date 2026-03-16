import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/failure_model.pkl")

# Example machine sensor values
data = pd.DataFrame({
    "Temperature": [92],
    "Vibration": [0.8],
    "Pressure": [36],
    "Runtime": [200]
})

# Predict failure
prediction = model.predict(data)

# Predict probability
probability = model.predict_proba(data)

print("Prediction:", prediction)
print("Failure Probability:", probability)
