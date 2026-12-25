import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_energy_data.csv")

df["Datetime"] = pd.to_datetime(df["Datetime"])

# Extract time-based features
df["Hour"] = df["Datetime"].dt.hour
df["Day"] = df["Datetime"].dt.day
df["Month"] = df["Datetime"].dt.month
df["DayOfWeek"] = df["Datetime"].dt.day_of_week
df["IsWeekend"] = (df["DayOfWeek"] >= 5).astype(int)

# Calculate rolling average
df["Rolling_Average"] = (
    df["Global_active_power"]
    .rolling(window=60, min_periods=1)
    .mean()
)

# Save feature dataset
df.to_csv("data/energy_features.csv", index=False)

print("Feature Engineering Completed!")
print("\nNew Features:")
print(df[[
    "Hour",
    "Day",
    "Month",
    "DayOfWeek",
    "IsWeekend",
    "Rolling_Average"
]].head())

print("\nFinal Dataset Shape:", df.shape)
print("\nSaved: data/energy_features.csv")