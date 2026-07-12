# 📊 Employee Attrition Prediction System

An end-to-end Machine Learning project that predicts whether an employee is likely to leave an organization based on HR-related attributes. This project demonstrates the complete machine learning workflow, including data preprocessing, model training, model evaluation, dashboard creation in Power BI, and deployment through a Streamlit web application.

---

## 🚀 Features

- 📌 Data Cleaning & Preprocessing
- 📊 Exploratory Data Analysis (EDA)
- 🤖 Machine Learning Model Training
- 📈 Employee Attrition Prediction
- 🌐 Interactive Streamlit Web Application
- 📉 Power BI Dashboard for HR Analytics
- 💡 HR Recommendations based on Prediction

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Power BI
- Jupyter Notebook

---

## 🤖 Machine Learning Models Used

- Logistic Regression
- Decision Tree
- Random Forest

The Random Forest model was selected as the final model due to its better overall performance and robustness on the employee attrition dataset.

---

## 📂 Project Structure

```text
Employee-Attrition-Prediction/
│
├── app/
│   └── app.py
│
├── dashboard/
│   └── Employee_Attrition_Dashboard.pbix
│
├── data/
│   ├── IBM_HR_Analytics.csv
│   └── processed/
│
├── images/
│   ├── powerbi_dashboard.png
│   ├── streamlit_home.png
│   ├── streamlit_prediction_1.png
│   └── streamlit_prediction_2.png
│
├── models/
│   ├── employee_attrition_model.pkl
│   └── feature_names.pkl
│
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   ├── 03_Model_Building.ipynb
│   └── 04_Model_Saving.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Power BI Dashboard

Interactive dashboard showing employee insights, attrition trends, overtime analysis, department-wise distribution, and other HR metrics.

![Power BI Dashboard](images/powerbi_dashboard.png)

---

# 💻 Streamlit Web Application

### 🏠 Home Page

Users can enter employee details and submit them for prediction.

![Home](images/streamlit_home.png)

---

### 🔍 Prediction Result (Part 1)

Displays the employee summary along with the prediction result.

![Prediction 1](images/streamlit_prediction_1.png)

---

### 📈 Prediction Result (Part 2)

Displays attrition probability and HR recommendations.

![Prediction 2](images/streamlit_prediction_2.png)

---

# 📈 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Data Preprocessing
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Model Saving
10. Power BI Dashboard Development
11. Streamlit Web Application

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/Employee-Attrition-Prediction.git
```

Navigate to the project folder

```bash
cd Employee-Attrition-Prediction
```

Install the required packages

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
cd app
streamlit run app.py
```

---

# 📊 Results

- Successfully trained multiple Machine Learning models.
- Built an interactive Streamlit application for real-time prediction.
- Designed a Power BI dashboard to visualize HR insights.
- Generated employee attrition predictions along with HR recommendations.

---

# 🎯 Future Enhancements

- Deploy the application to Streamlit Community Cloud or Render.
- Improve prediction using additional employee features.
- Add user authentication for HR administrators.
- Integrate with HR Management Systems (HRMS).
- Enable batch prediction using CSV file uploads.

---

# 👩‍💻 Developed By

**Leesa M**

Computer Science and Engineering Student

---

## ⭐ If you found this project useful, consider giving it a star on GitHub.