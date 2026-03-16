import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("data/machine_data.csv")

# Features
X = data[["Temperature", "Vibration", "Pressure", "Runtime"]]

# Target
y = data["Failure"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/failure_model.pkl")

print("Model trained successfully!")
