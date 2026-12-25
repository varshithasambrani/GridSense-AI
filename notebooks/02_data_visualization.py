import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/cleaned_energy_data.csv")

# Convert datetime column
df["Datetime"] = pd.to_datetime(df["Datetime"])

# Plot electricity consumption
plt.figure(figsize=(12, 5))

plt.plot(
    df["Datetime"].iloc[:1000],
    df["Global_active_power"].iloc[:1000]
)

plt.title("Electricity Consumption Pattern")
plt.xlabel("Date and Time")
plt.ylabel("Global Active Power (kW)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("data/energy_consumption.png")
plt.show()
print("\nElectricity Usage Statistics:")
print(df["Global_active_power"].describe())

print("\nHighest Electricity Consumption:")
print(df["Global_active_power"].max())

print("\nLowest Electricity Consumption:")
print(df["Global_active_power"].min())

print("\nAverage Electricity Consumption:")
print(df["Global_active_power"].mean())