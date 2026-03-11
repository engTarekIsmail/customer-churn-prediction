# 📉 Customer Churn Prediction

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?style=flat&logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=flat&logo=scikit-learn)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat)

> A Machine Learning web application that predicts whether a customer will **Churn (leave)** or **Stay**, built with Naive Bayes Classifier and deployed using Streamlit.

---

## 🖥️ App Preview

![App Preview](Picture/app_preview.png)

---

## 📌 Project Overview

Customer churn is one of the biggest challenges businesses face. This project uses **Supervised Machine Learning** to predict churn based on customer demographics and activity data, helping businesses take proactive action to retain customers.

---

## 📊 Dataset

| Feature | Description |
|---|---|
| `Age` | Customer age |
| `Tenure` | Number of months the customer has been with the company |
| `Sex` | Customer gender (Male / Female) |
| `Churn` | Target variable — Yes (Left) / No (Stayed) |

---

## 🔧 Tech Stack

- **Python 3**
- **Pandas & NumPy** — Data manipulation
- **Scikit-Learn** — Naive Bayes Classifier
- **Imbalanced-Learn** — SMOTE for handling imbalanced data
- **Streamlit** — Web application
- **Joblib** — Model saving & loading

---

## 🚀 Workflow

1. **Data Loading & Exploration** — Understanding the dataset
2. **Data Preprocessing** — Encoding categorical variables (Sex, Churn)
3. **Handling Imbalanced Data** — Using SMOTE to balance classes
4. **Model Training** — Gaussian Naive Bayes Classifier
5. **Model Evaluation** — Accuracy, Classification Report, Confusion Matrix
6. **Web App Deployment** — Interactive Streamlit application

---

## 🌐 Web App Features

- 🎚️ **Interactive Sidebar** — Adjust Age, Tenure, and Gender
- 📊 **Prediction Probabilities** — Shows probability for Stay vs Leave
- ✅ **Instant Prediction** — Customer Will Stay or Leave
- 📈 **Dataset Statistics** — Total Customers, Average Age, Average Tenure

---

## ⚙️ How to Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/customer-churn-prediction.git

# 2. Navigate to the project
cd customer-churn-prediction

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

---

## 📁 Project Structure

```
customer-churn-prediction/
│
├── app.py                  # Streamlit web application
├── model.pkl               # Saved trained model
├── README.md
├── requirements.txt
├── Data/
│   └── customers.csv       # Dataset
└── Picture/
    └── app_preview.png     # App screenshot
```

---

## 📦 Requirements

```
streamlit
pandas
numpy
scikit-learn
joblib
imbalanced-learn
```

---

## 👨‍💻 Author

**Tarek Ismail** | Data Mining Project

---

⭐ لو عجبك المشروع متنساش تعمل Star على الريبو!
