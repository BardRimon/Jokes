import pandas as pd

import streamlit as st
df = pd.read_csv("jokes.csv")
ratings = df['rating'].unique()
# паланская


st.header("Фильтры")

filter_col1, filter_col2 = st.columns([1,1])
with filter_col1:



    user_theme = st.selectbox(
        "Темы",
        df['theme'].unique(),
        placeholder='poshlie-i-intimnie',
        index=26
    )
    select_range = st.select_slider(
        "Выберите рейнтинг",
        options=range(min(ratings), max(ratings)),
        value=(-1, 50),
    )

    # st.write(type(select_range[0]))
filtered_df = df[(df['theme'] == user_theme) & (df['rating'] <= select_range[1]) & (df['rating'] >= select_range[0])]

with filter_col2:
    st.subheader('Количество анекдотов')
    st.info(len(filtered_df), icon='🟰')
# user_theme =




# st.write(len(df[[['theme'] == user_theme]]))
#
# st.text(f"{df[[df['theme'] == user_theme, 'text']].iloc[user_input]}")

# styled_df = df['text'].iloc[user_input].style.set_properties(**{
#     'white-space': 'normal',       # перенос текста, если не помещается
#     'max-width': '300px',           # максимальная ширина столбца (можно варьировать)
#     'text-align': 'left'
# })



col1, col2, col3 = st.columns([3, 3, 1])

with col1:
    user_input = st.number_input(
        label="Анекдот №:",  # Текст над полем ввода
        min_value=0,  # Минимальное допустимое значение
        max_value=len(df),  # Максимальное допустимое значение (опционально)
        value=0,  # Значение по умолчанию
        step=1,  # Шаг изменения (целые числа)
        width=80
    )
selected_row = filtered_df.iloc[user_input]
with col2:
    st.info(selected_row['theme'], icon='#️⃣')


with col3:
    st.info(selected_row['rating'], icon='⭐', width="stretch")

st.text(selected_row['text'])