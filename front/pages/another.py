import streamlit as st

# Инициализация session_state
if "psw" not in st.session_state:
    st.session_state["psw"] = ""  # или любое значение по умолчанию

st.write(f'Ваш пароль (мы все еще его знаем!): {st.session_state["psw"]}')
