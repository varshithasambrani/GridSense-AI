import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load feature dataset
df = pd.read_csv("data/energy_features.csv")

# Select features for AI model
features = [
    "Global_active_power",
    "Global_reactive_power",
    "Voltage",
    "Global_intensity",
    "Sub_metering_1",
    "Sub_metering_2",
    "Sub_metering_3",
    "Hour",
    "DayOfWeek",
    "Rolling_Average"
]

X = df[features]

# Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.01,
    random_state=42,
    n_jobs=-1
)

model.fit(X)

# Detect anomalies
df["Anomaly"] = model.predict(X)

# Convert labels
df["Anomaly"] = df["Anomaly"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Save model and results
joblib.dump(model, "models/isolation_forest.pkl")
df.to_csv("data/anomaly_results.csv", index=False)

print("AI Model Training Completed!")
print("\nAnomaly Results:")
print(df["Anomaly"].value_counts())

print("\nModel saved successfully!")