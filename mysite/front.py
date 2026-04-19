import streamlit as st
import requests

st.title('Проверка на Диабет')
beremen=st.number_input('Беременности', value=0)
glucose=st.number_input('Глюкозы', value=0)
bloodpressure=st.number_input('Артериальное давление', value=0)
skinthickness= st.number_input('Толщина кожи', value=0)
insulin=st.number_input('Инсулин', value=0)
bmi = st.number_input('ИМТ', value=0)
diabetespedigreeFunction= st.number_input('Степень функции диабета', value=0)
age = st.number_input('Возраст', value=0)
api_url = "http://127.0.0.1:8001/predict"
data = {
    'Pregnancies': beremen,
    'Glucose': glucose,
    'BloodPressure': bloodpressure,
    'SkinThickness': skinthickness,
    'Insulin': insulin,
    'BMI': bmi,
    'DiabetesPedigreeFunction': diabetespedigreeFunction,
    'Age': age
}



if st.button('Проверка'):

    try:
        answer = requests.post(api_url, json=data,timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            prediction = result.get('Diabete')

            if prediction == 1:
                text = "Yes"
            else:
                text = "No"

            st.success(f"Результат: {text}")



        else:
            st.error(f'Error: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')