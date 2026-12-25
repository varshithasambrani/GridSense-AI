import pandas as pd
import matplotlib.pyplot as plt

# Load anomaly results
df = pd.read_csv("data/anomaly_results.csv")

# Count normal and anomalous readings
counts = df["Anomaly"].value_counts()

print("Model Evaluation Results")
print("------------------------")
print(counts)

# Calculate anomaly percentage
anomaly_percentage = (
    counts.get("Anomaly", 0) / len(df)
) * 100

print(f"\nAnomaly Percentage: {anomaly_percentage:.2f}%")

# Visualize results
counts.plot(kind="bar", title="Normal vs Anomalous Readings")

plt.xlabel("Reading Type")
plt.ylabel("Number of Readings")
plt.tight_layout()

plt.savefig("data/anomaly_comparison.png")
plt.show()

print("\nEvaluation completed!")