# ⚡ GridSense AI
### Intelligent Energy Anomaly Detection System

GridSense AI is an end-to-end machine learning project that analyzes household electricity consumption patterns and detects unusual energy usage readings using an unsupervised learning algorithm.

## 🎯 Project Objective

To develop an intelligent energy monitoring system that analyzes historical electricity consumption data and automatically identifies unusual consumption patterns using machine learning.

## 🚀 Key Features

- Electricity consumption data preprocessing
- Missing value detection and handling
- Feature engineering and extraction
- Energy consumption visualization
- Anomaly detection using Isolation Forest
- Interactive Streamlit dashboard
- Normal and anomalous reading analysis
- Daily anomaly trend visualization
- Interactive reading filters
- Downloadable anomaly reports

## 🧠 Machine Learning Approach

**Algorithm: Isolation Forest**

Isolation Forest is an unsupervised machine learning algorithm used to identify unusual observations in a dataset.

GridSense AI uses this algorithm to flag electricity readings that differ from learned consumption patterns.

**Model Configuration:**
- Algorithm: Isolation Forest
- Number of estimators: 100
- Contamination: 0.01
- Random state: 42

## 📊 Dataset Information

**Dataset:** Individual Household Electric Power Consumption

**Source:** UCI Machine Learning Repository

- Original readings: 2,075,259
- Cleaned readings: 2,049,280
- Features after feature engineering: 14
- Missing values after cleaning: 0

## 📈 Model Results

| Category | Readings |
|---|---:|
| Normal | 2,028,787 |
| Anomaly | 20,493 |
| Total | 2,049,280 |

**Detected anomaly rate:** 1.00%

*Note: These are model-generated anomaly classifications, not ground-truth accuracy measurements.*

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## 🏗️ Project Workflow

1. Dataset collection
2. Data exploration
3. Data cleaning and preprocessing
4. Feature engineering
5. Model training using Isolation Forest
6. Anomaly detection
7. Model result analysis
8. Interactive dashboard development

## 📁 Project Structure

```text
GridSense-AI/
│
├── app/
│   └── dashboard.py
│
├── data/
│   ├── energy_consumption.png
│   └── anomaly_comparison.png
│
├── models/
│   └── isolation_forest.pkl
│
├── notebooks/
│   ├── 01_data_exploration.py
│   ├── 02_data_visualization.py
│   ├── 03_feature_engineering.py
│   ├── 04_anomaly_detection.py
│   └── 05_model_evaluation.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/varshithasambrani/GridSense-AI.git
cd GridSense-AI
```

### 2. Create and activate virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

Download the Individual Household Electric Power Consumption dataset from the UCI Machine Learning Repository.

Place the downloaded file named `household_power_consumption.txt` inside the `data/` folder.

### 5. Generate the project data

Run the following scripts in order from the project root directory:

```bash
python notebooks/01_data_exploration.py
python notebooks/02_data_visualization.py
python notebooks/03_feature_engineering.py
python notebooks/04_anomaly_detection.py
python notebooks/05_model_evaluation.py
```

These scripts generate the cleaned dataset, engineered features and anomaly results required by the dashboard.

### 6. Launch the dashboard

```bash
streamlit run app/dashboard.py
```

Open the local URL displayed in the terminal to explore the dashboard.
### 7. Dashboard Report

[View GridSense AI Dashboard PDF](data/dashboard_overview.pdf)
## 🔮 Future Improvements

- Real-time electricity consumption monitoring
- Advanced anomaly analysis
- Improved model evaluation
- Energy usage forecasting
- Cloud deployment
- Automated energy consumption alerts

## 👩‍💻 Developed By

**Varshitha Sri Priya Sambrani**

B.Sc. Artificial Intelligence Student

GitHub: https://github.com/varshithasambrani

---

*GridSense AI – Making Energy Monitoring Smarter with Machine Learning.*