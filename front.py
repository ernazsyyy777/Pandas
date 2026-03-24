import streamlit as st
import requests
api_url = "http://127.0.0.1:8001/predict"

st.title('Прогноз writing score')

gender = st.selectbox('Пол:', ['male', 'female'])
race = st. selectbox ('Группа: ', ['group A' , 'group B' , 'group C', 'group D' , 'group E' ])
parental = st. selectbox ('Оброзование: ',  ["bachelor's degree", "high school", "master's degree"
                                                      "some college", "some high school", "associate's degree"])
lunch = st.selectbox('Обед: ', ['standard', 'free/reduced'])
test = st.selectbox('Тест: ', ['completed', 'none'])
math_score = st.number_input('Баллы по математике: ', value=0)
reading_score = st.number_input('Баллы по reading: ', value=0)



student_data = {
    "gender": gender,
    "race_ethnicity": race,
    "parental": parental,
    "test": lunch,
    "lunch": test,
    "math_score": math_score,
    "reading_score": reading_score}


if st.button('Проверка'):

    try:

        answer = requests.post(api_url, json=student_data, timeout=10)
        if answer.status_code == 200:
            result = answer. json()
            st.success(f'Рузультат: {result.get('Writing_score')}')
            #st.json(result)
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions. RequestException:
        st.error(f'Нe удалось подключиться к API')
