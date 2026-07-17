import streamlit as st


with st.container(border=True, horizontal_alignment="center", vertical_alignment="center"):
    st.title('Меня зовут Кот')
    st.badge("❤️ Погладь меня ❤️", color="red")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRggmpieE5NR7wYmvRst59UvRj3n-yE0ffdXpj7MArKHg&s")
    if st.button("Погладить Кота"):
        st.switch_page("pages/book1.py")