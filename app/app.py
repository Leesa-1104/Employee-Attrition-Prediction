import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# Load Model
# --------------------------------------------------
model = joblib.load("../models/employee_attrition_model.pkl")
feature_names = joblib.load("../models/feature_names.pkl")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
with st.sidebar:
    st.title("📊 HR Analytics")
    st.markdown("---")

    st.write("### Employee Attrition Prediction")
    st.write(
        "Predict whether an employee is likely to leave the organization using Machine Learning."
    )

    st.markdown("---")

    st.write("**Algorithms Used**")
    st.write("• Logistic Regression")
    st.write("• Decision Tree")
    st.write("• Random Forest")

    st.markdown("---")
    st.write("Developed by: **Leesa M**")

# --------------------------------------------------
# Title
# --------------------------------------------------
st.title("📊 Employee Attrition Prediction System")

st.write(
    "Enter employee details below and click **Predict Attrition**."
)

st.divider()

# --------------------------------------------------
# Employee Inputs
# --------------------------------------------------
st.header("📝 Employee Information")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=60,
        value=30
    )

    monthly_income = st.number_input(
        "Monthly Income",
        min_value=1000,
        max_value=30000,
        value=5000
    )

    distance = st.number_input(
        "Distance From Home",
        min_value=1,
        max_value=30,
        value=5
    )

with col2:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    overtime = st.selectbox(
        "OverTime",
        ["Yes", "No"]
    )

    department = st.selectbox(
        "Department",
        [
            "Sales",
            "Research & Development",
            "Human Resources"
        ]
    )

job_role = st.selectbox(
    "Job Role",
    [
        "Sales Executive",
        "Research Scientist",
        "Laboratory Technician",
        "Manufacturing Director",
        "Healthcare Representative",
        "Manager",
        "Sales Representative",
        "Research Director",
        "Human Resources"
    ]
)

business_travel = st.selectbox(
    "Business Travel",
    [
        "Non-Travel",
        "Travel_Rarely",
        "Travel_Frequently"
    ]
)

st.write("")

predict = st.button(
    "🔍 Predict Attrition",
    use_container_width=True
)

# --------------------------------------------------
# Prediction
# --------------------------------------------------
if predict:

    # Create dictionary of all features
    input_data = {feature: 0 for feature in feature_names}

    # Numerical Features
    if "Age" in input_data:
        input_data["Age"] = age

    if "MonthlyIncome" in input_data:
        input_data["MonthlyIncome"] = monthly_income

    if "DistanceFromHome" in input_data:
        input_data["DistanceFromHome"] = distance

    # Gender
    if gender == "Male":
        if "Gender_Male" in input_data:
            input_data["Gender_Male"] = 1

    # Overtime
    if overtime == "Yes":
        if "OverTime_Yes" in input_data:
            input_data["OverTime_Yes"] = 1

    # Department
    if department == "Sales":
        if "Department_Sales" in input_data:
            input_data["Department_Sales"] = 1

    elif department == "Research & Development":
        if "Department_Research & Development" in input_data:
            input_data["Department_Research & Development"] = 1

    # Business Travel
    if business_travel == "Travel_Rarely":
        if "BusinessTravel_Travel_Rarely" in input_data:
            input_data["BusinessTravel_Travel_Rarely"] = 1

    elif business_travel == "Travel_Frequently":
        if "BusinessTravel_Travel_Frequently" in input_data:
            input_data["BusinessTravel_Travel_Frequently"] = 1

    # Job Role
    job_column = f"JobRole_{job_role}"

    if job_column in input_data:
        input_data[job_column] = 1

    # Create DataFrame
    input_df = pd.DataFrame([input_data])

    # Employee Summary
    st.subheader("📋 Employee Summary")

    summary = pd.DataFrame({
        "Feature": [
            "Age",
            "Monthly Income",
            "Distance From Home",
            "Gender",
            "Department",
            "Job Role",
            "Business Travel",
            "OverTime"
        ],
        "Value": [
            age,
            monthly_income,
            distance,
            gender,
            department,
            job_role,
            business_travel,
            overtime
        ]
    })

    st.table(summary)

    # Prediction
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    st.divider()

    if prediction == 1:

        st.error("🔴 Employee is likely to Leave")

        st.metric(
            "Attrition Risk",
            f"{probability:.2%}"
        )

        st.progress(float(probability))

        st.warning("""
### HR Recommendation

• Schedule a one-on-one discussion.

• Review workload and work-life balance.

• Offer career growth opportunities.

• Consider retention strategies.
""")

    else:

        st.success("🟢 Employee is likely to Stay")

        st.metric(
            "Attrition Risk",
            f"{probability:.2%}"
        )

        st.progress(float(probability))

        st.info("""
### HR Recommendation

• Maintain employee engagement.

• Continue learning opportunities.

• Monitor satisfaction periodically.
""")

# --------------------------------------------------
# About Project
# --------------------------------------------------
with st.expander("📖 About this Project"):

    st.write("""
### Employee Attrition Prediction using Machine Learning

#### Technologies Used

- Python
- Pandas
- Scikit-Learn
- Streamlit
- Power BI

#### Machine Learning Algorithms

- Logistic Regression
- Decision Tree
- Random Forest

#### Objective

Predict whether an employee is likely to leave the organization based on HR-related information.

This project demonstrates an end-to-end Machine Learning workflow including data preprocessing, model training, dashboard development, and web application deployment.
""")