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


pip install -r requirements.txt

Run the app:

streamlit run app.py
The app will open in your browser, where you can input customer data and get churn predictions.



👩‍💻 Author
Nahla Kilany

 Power BI Developer | Data Analyst

Skills: SQL | Power BI | Python | Data Analysis | Machine Learning





