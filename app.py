import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.pkl")

st.title("Customer Prediction")

country = st.selectbox("Country", ["France", "Germany", "Spain"], key="country")
gender = st.selectbox("Gender", ["Male", "Female"], key="gender")

age = st.number_input("Age", key="age")
tenure = st.number_input("Tenure", key="tenure")
balance = st.number_input("Balance", key="balance")
products_number = st.number_input("Products Number", key="products")
credit_score = st.number_input("Credit Score", key="score")
estimated_salary = st.number_input("Estimated Salary", key="salary")

credit_card = st.selectbox("Credit Card", [0,1], key="card")
active_member = st.selectbox("Active Member", [0,1], key="active")


if st.button("Predict"):

    data = pd.DataFrame({

        "country":[country],
        "gender":[gender],
        "age":[age],
        "tenure":[tenure],
        "balance":[balance],
        "products_number":[products_number],
        "credit_score":[credit_score],
        "estimated_salary":[estimated_salary],
        "credit_card":[credit_card],
        "active_member":[active_member],

        "age_group":["adult"],
        "high_balance":[1 if balance > 100000 else 0],
        "balance_per_product":[balance/(products_number+1)],
        "tenure_bucket":["medium"],
        "salary_balance_ratio":[estimated_salary/(balance+1)]
    })


    result = model.predict(data)

    st.success(f"Prediction: {result[0]}")