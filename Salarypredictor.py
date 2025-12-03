import streamlit as st
import joblib

model = joblib.load('salarypredictor.pkl')

st.title('Salary Predictor')

age = st.number_input('Enter Age: ')
gender = st.number_input('Enter Gender: ')
edulevel= st.number_input('Enter Education level: ')
jbt = st.number_input('Enter Job Title: ')
yox= st.number_input('Enter years of experience: ')


newdata = [[age, gender, edulevel, jbt, yox]]

if st.button('predict'):
    pred=model.predict(newdata)
    st.success(f'Predicted salary is {pred}')

