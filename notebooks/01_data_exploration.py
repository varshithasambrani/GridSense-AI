import pandas as pd

file_path = "data/household_power_consumption.txt"

df = pd.read_csv(
    file_path,
    sep=";",
    na_values="?"
)

print("Before Cleaning:")
print("Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())

# Convert Date and Time into datetime
df["Datetime"] = pd.to_datetime(
    df["Date"] + " " + df["Time"],
    dayfirst=True
)

# Remove original Date and Time columns
df.drop(columns=["Date", "Time"], inplace=True)

# Remove rows containing missing values
df.dropna(inplace=True)

# Sort records by datetime
df.sort_values("Datetime", inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

print("\nAfter Cleaning:")
print("Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())

print("\nCleaned Dataset Preview:")
print(df.head())

# Save cleaned dataset
df.to_csv("data/cleaned_energy_data.csv", index=False)

print("\nCleaned dataset saved successfully!")