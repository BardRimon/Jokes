import pandas as pd

import streamlit as st
df = pd.read_csv("jokes.csv")

# паланская

user_input = st.number_input(
    label="Анекдот №:",  # Текст над полем ввода
    min_value=0,            # Минимальное допустимое значение
    max_value=len(df),          # Максимальное допустимое значение (опционально)
    value=0,               # Значение по умолчанию
    step=1,                 # Шаг изменения (целые числа)
    width=2
)


st.text(f"Тема: {df['theme'].iloc[user_input]} \n\n {df['text'].iloc[user_input]}")

