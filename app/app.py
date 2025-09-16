import streamlit as st
import pandas as pd 
import numpy as np 
import joblib

import streamlit as st
st.title('Customer Churn Prediction')
st.write("this simple app uses & saved naive bayse model to predict Customer Churn")

import streamlit as st
import pandas as pd 
df = pd.read_excel("churn_dataset.xlsx")
st.subheader("Dataet Preview")
st.write(df.head())


import joblib
model= joblib.load("model_naive_bayes.pkl")
 

import numpy as np
import streamlit as st
st.title('User Information Form')
Age = st.number_input("Enter your Age:", min_value=0, max_value=100, value=30)
Tenure = st.number_input("Enter your Tenure:", min_value=0, max_value=100, value=5)
Sex = st.selectbox("Select your Gender:", ['Male', 'Female'])
MonthlyCharges = st.number_input("Enter your Monthly Charges:", min_value=0, max_value=10000, value=70)

if st.button('predict'):
   
 gender_numeric = 1 if Sex == 'Male' else 0
 input_data = np.array([[Age, Tenure, gender_numeric, MonthlyCharges]])



#make prediction 

 prediction = model.predict(input_data)
 probability = model.predict_proba(input_data)
 churn_label = 'Yes' if prediction[0] == 1 else 'No'


# Show results
 import streamlit as st
 st.subheader('Prediction Result')
 st.write(f'Prediction: **{churn_label}**')
 st.write(f'Probability: **{probability[0][prediction[0]]:.2f}**')
