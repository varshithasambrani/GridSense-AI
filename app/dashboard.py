import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="GridSense AI",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ GridSense AI")
st.subheader("Intelligent Energy Anomaly Detection System")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("data/anomaly_results.csv")

df = load_data()

# Metrics
total = len(df)
normal = (df["Anomaly"] == "Normal").sum()
anomalies = (df["Anomaly"] == "Anomaly").sum()
percentage = (anomalies / total) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Readings", f"{total:,}")
col2.metric("Normal Readings", f"{normal:,}")
col3.metric("Anomalies", f"{anomalies:,}")
col4.metric("Anomaly Rate", f"{percentage:.2f}%")

st.divider()

# Anomaly chart
st.subheader("Normal vs Anomalous Readings")

counts = df["Anomaly"].value_counts()

fig, ax = plt.subplots()
counts.plot(kind="bar", ax=ax)
ax.set_xlabel("Reading Type")
ax.set_ylabel("Number of Readings")
st.pyplot(fig)

# Energy consumption
st.subheader("Electricity Consumption Pattern")

sample = df.head(1000)

fig2, ax2 = plt.subplots()
ax2.plot(sample["Global_active_power"])
ax2.set_xlabel("Reading Number")
ax2.set_ylabel("Active Power (kW)")
ax2.set_title("Energy Consumption – First 1000 Readings")
st.pyplot(fig2)
# Anomaly Trend Chart
st.subheader("📈 Anomaly Detection Trend")

df["Datetime"] = pd.to_datetime(df["Datetime"])

daily_anomalies = (
    df[df["Anomaly"] == "Anomaly"]
    .set_index("Datetime")
    .resample("D")
    .size()
)

st.line_chart(daily_anomalies)

st.caption("Daily count of readings flagged as anomalous by the model.")
# Interactive anomaly filter
st.subheader("Explore Energy Readings")

selected_type = st.selectbox(
    "Select Reading Type",
    ["All", "Normal", "Anomaly"]
)

if selected_type == "All":
    filtered_data = df
else:
    filtered_data = df[df["Anomaly"] == selected_type]

st.write(f"Showing {len(filtered_data):,} readings")

st.dataframe(
    filtered_data.head(100),
    use_container_width=True
)
# Download anomaly records
st.subheader("Download Anomaly Report")

anomaly_data = df[df["Anomaly"] == "Anomaly"]

csv = anomaly_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Anomaly Report",
    data=csv,
    file_name="GridSense_Anomaly_Report.csv",
    mime="text/csv"
)