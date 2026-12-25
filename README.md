# ⚡ GridSense AI
### Intelligent Energy Anomaly Detection System

GridSense AI is a machine learning-based energy monitoring system designed to identify unusual electricity consumption patterns using historical household power consumption data.

## 🎯 Project Objective
To analyze electricity usage patterns and automatically identify unusual readings using an unsupervised machine learning algorithm.

## 🚀 Key Features
- Energy consumption data preprocessing
- Missing value handling
- Feature engineering
- Electricity consumption visualization
- Anomaly detection using Isolation Forest
- Interactive Streamlit dashboard
- Normal vs anomalous reading analysis
- Downloadable anomaly reports in CSV format

## 🧠 Machine Learning Algorithm
**Isolation Forest**

An unsupervised machine learning algorithm used to identify unusual patterns in energy consumption data.

## 📊 Dataset Information
- Total cleaned readings: 2,049,280
- Total features after feature engineering: 14
- Anomaly detection contamination setting: 1%

## 📈 Model Results
| Category | Readings |
|---|---:|
| Normal | 2,028,787 |
| Anomaly | 20,493 |
| Total | 2,049,280 |

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## 📁 Project Structure
```text
GridSense-AI/
│
├── app/
│   └── dashboard.py
│
├── data/
│   ├── cleaned_energy_data.csv
│   ├── energy_features.csv
│   ├── anomaly_results.csv
│   └── energy_consumption.png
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
└── README.md
```

## ▶️ How to Run

1. Clone the repository.
2. Install the required packages.
3. Activate the virtual environment.
4. Run the Streamlit dashboard.

```bash
pip install -r requirements.txt
streamlit run app/dashboard.py
```

## 🔮 Future Improvements
- Real-time energy monitoring
- Advanced anomaly analysis
- Interactive trend visualization
- Improved model evaluation
- Cloud deployment

## 👩‍💻 Developed By
Varshitha Sri Priya Sambrani

B.Sc. Artificial Intelligence Student
