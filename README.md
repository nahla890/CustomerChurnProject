# 📊 Customer Churn & Clustering Project

## 📌 Overview
This repository contains two main parts of customer analytics:  
1. **Clustering Analysis (KMeans)** – Grouping mall customers based on their purchasing behavior.  
2. **Customer Churn Prediction** – Predicting whether a customer will leave using a **Naive Bayes model**, deployed with **Streamlit** for interactive predictions.

The project demonstrates skills in **SQL, Data Analysis, Machine Learning, and Power BI**.

---

## 🛠️ Technologies Used
- **Python** (Pandas, NumPy, Scikit-learn, Joblib)
- **Jupyter Notebook**
- **Streamlit**
- **Excel** (dataset source)

---

## 📂 Project Structure
CustomerChurnProject/
│
├── LAB2CLUSTERING.ipynb # Clustering analysis with KMeans
├── Lap2Naivebyes.ipynb # Naive Bayes churn prediction notebook
├── model_naive_bayes.pkl # Trained Naive Bayes model (saved with joblib)
├── churn_dataset.xlsx # Customer churn dataset
├── app.py # Streamlit web application
├── requirements.txt # Required Python libraries
└── README.md # Project documentation

yaml
Copy code

---

## 🔍 Project Details

### 1️⃣ Clustering (KMeans)
- Performed **data preprocessing** and **feature scaling**.  
- Applied **KMeans clustering** to identify customer groups.  
- Visualized clusters to understand customer segments (e.g., high spenders vs. low spenders).  

📓 Code: [`LAB2CLUSTERING.ipynb`](./LAB2CLUSTERING.ipynb)

---

### 2️⃣ Customer Churn Prediction
- Preprocessed churn dataset.  
- Trained a **Naive Bayes model**.  
- Saved the trained model (`.pkl`).  
- Built a **Streamlit app** that:  
  - Accepts user input (Age, Tenure, Gender, Monthly Charges).  
  - Predicts churn (Yes/No).  
  - Displays prediction probability.  

📓 Notebook: [`Lap2Naivebyes.ipynb`](./Lap2Naivebyes.ipynb)  
⚙️ Model: [`model_naive_bayes.pkl`](./model_naive_bayes.pkl)  
🖥️ App: [`app.py`](./app.py)  

---

## 🚀 How to Run the Streamlit App

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/CustomerChurnProject.git
   cd CustomerChurnProject
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the app:

bash
Copy code
streamlit run app.py
The app will open in your browser, where you can input customer data and get churn predictions.



👩‍💻 Author
Nahla Kilany

 Power BI Developer | Data Analyst

Skills: SQL | Power BI | Python | Data Analysis | Machine Learning



yaml
Copy code

---

### 📄 requirements.txt (انسخي ده في ملف جديد بنفس الاسم)
pandas
numpy
scikit-learn
streamlit
joblib
openpyxl

pgsql
Copy code

---

### 📄 app.py (تأكدي إن الكود بتاعك موجود في ملف منفصل)
```python
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Title
st.title('Customer Churn Prediction')
st.write("This simple app uses a saved Naive Bayes model to predict Customer Churn.")

# Load dataset
df = pd.read_excel("churn_dataset.xlsx")
st.subheader("Dataset Preview")
st.write(df.head())

# Load model
model = joblib.load("model_naive_bayes.pkl")

# User input form
st.title('User Information Form')
Age = st.number_input("Enter your Age:", min_value=0, max_value=100, value=30)
Tenure = st.number_input("Enter your Tenure:", min_value=0, max_value=100, value=5)
Sex = st.selectbox("Select your Gender:", ['Male', 'Female'])
MonthlyCharges = st.number_input("Enter your Monthly Charges:", min_value=0, max_value=10000, value=70)

if st.button('Predict'):
    gender_numeric = 1 if Sex == 'Male' else 0
    input_data = np.array([[Age, Tenure, gender_numeric, MonthlyCharges]])
    
    # Make prediction
    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)
    churn_label = 'Yes' if prediction[0] == 1 else 'No'
    
    # Show results
    st.subheader('Prediction Result')
    st.write(f'Prediction: **{churn_label}**')
    st.write(f'Probability: **{probability[0][prediction[0]]:.2f}**')