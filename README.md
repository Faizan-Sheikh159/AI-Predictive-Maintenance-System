# 🔧 AI-Powered Predictive Maintenance System for IoT Devices

## 📌 Overview
This project is an industry-oriented Machine Learning system designed to predict machine failures using IoT sensor data. It simulates real-world industrial scenarios where equipment health is continuously monitored to avoid unexpected breakdowns.

The system analyzes sensor data such as temperature, vibration, and pressure to classify whether a machine is likely to fail or continue operating normally.

---

## 🎯 Problem Statement
In industries like manufacturing, power plants, and automotive sectors, unexpected machine failures lead to:
- High downtime
- Increased maintenance cost
- Production loss

This project solves the problem by:
- Predicting failures in advance
- Enabling proactive maintenance
- Improving operational efficiency

---

## 🏭 Industry Relevance
This system can be applied in:
- Manufacturing plants 🏭
- Power generation ⚡
- Automotive industry 🚗
- Aviation ✈️
- Smart factories (Industry 4.0)

---

## ⚙️ Tech Stack
- Python 🐍
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

---

## 📊 Dataset
This project uses an industrial IoT-based dataset containing:
- Temperature
- Vibration
- Pressure
- Machine failure labels (0 = Normal, 1 = Failure)

📌 You can download similar datasets from Kaggle:
- "AI4I 2020 Predictive Maintenance Dataset"

---

## 🧠 Project Architecture
Sensor Data → Preprocessing → Feature Engineering → ML Model → Prediction → Visualization


---

## 📁 Folder Structure
AI-Predictive-Maintenance-IoT/
│
├── data/ # Dataset (not uploaded if large)
├── src/ # Core modules
├── models/ # Saved ML models
├── outputs/ # Predictions & results
├── images/ # Graphs & visuals
├── main.py # Main pipeline
├── requirements.txt
├── README.md
└── .gitignore


---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd AI-Predictive-Maintenance-IoT
```

### 2.Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

### 3. Install dependencies
pip install -r requirements.txt

### ▶️ Usage

Run the project:

python main.py

### 📈 Output

The system generates:

- Prediction results 
- Visualization graphs 
- Model performance metrics 

### 📊 Sample Results
- Accuracy: ~85–95%
- Failure detection visualization
- Actual vs Predicted comparison graph

### 📸 Screenshots 

Add the following images to /images:

- Confusion matrix

![Confusion Matrix](images/confusion_matrix.png)
- Feature Importance

![Feature Importance](images/feature_importance.png)

### 🧪 Features
- Predict machine failure using ML
- Clean modular code 
- Visualization of predictions
- Industry-style project structure

### 📚 Learning Outcomes
- Understanding predictive maintenance
- Working with IoT sensor data
- Feature engineering
- Machine learning model building
- Model evaluation

### 🚀 Future Improvements
- Real-time data streaming
- LSTM-based time series prediction
- Flask/Streamlit dashboard
- Deployment on cloud


Feel free to fork this repo and improve the project.

### 📬 Contact

If you found this project useful, connect with me on LinkedIn 🚀

⭐ If you like this project, don’t forget to star the repo!


