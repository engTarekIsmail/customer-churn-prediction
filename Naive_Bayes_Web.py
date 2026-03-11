import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.markdown(
    "<h1 style='text-align: center; white-space: nowrap;'>📊 Customer Churn Prediction System</h1>",
    unsafe_allow_html=True
)
st.markdown("Machine Learning Model using Naive Bayes 🤖")

df = pd.read_excel("churn_dataset.xlsx")
st.subheader("Data set Review")
st.write(df.head(7))

model = joblib.load("model_gnb.pkl")

species_lables = {0 :'No' , 1 : 'Yes'}

st.sidebar.title("Customer Information")

age = st.sidebar.slider(
    "Age",
    int(df['Age'].min()),
    int(df['Age'].max())
)

tenure = st.sidebar.slider(
    "Tenure",
    int(df['Tenure'].min()),
    int(df['Tenure'].max())
)

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])

sex = 1 if gender == "Male" else 0

input_data = np.array([[age, tenure, sex]])

prediction = model.predict(input_data)[0]
model_prediction = model.predict_proba(input_data)[0]


prediction = model.predict(input_data)[0]
model_prediction = model.predict_proba(input_data)[0]

st.subheader("Prediction Probabilities")

labels = ["No (Customer Stay)", "Yes (Customer Leave)"]

for label, prob in zip(labels, model_prediction):
    st.write(f"{label}: {prob*100:.2f}%")
    st.progress(float(prob))
    
    
if prediction == 1:
    st.error("⚠️ Customer Will Leave")
else:
    st.success("✅ Customer Will Stay")
    
st.subheader("Dataset Statistics")

st.write("Total Customers:", len(df))
st.write("Average Age:", df["Age"].mean())
st.write("Average Tenure:", df["Tenure"].mean())

st.markdown("---")
st.caption("Developed by Tarek Ismail | Data Mining Project")
