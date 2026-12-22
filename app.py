import streamlit as st

st.title("Practicar Inglés 🇺🇸")
st.write("Aquí vamos a practicar inglés")



st.page_link("pages/practica.py", label="Ir a Practicar 🇺🇸")
st.page_link("pages/chatbot.py", label="Ir al Chatbot 🤖")

if st.button("🇺🇸 Ir a Practicar", use_container_width=True):
    st.switch_page("pages/practica.py")

if st.button("🤖 Ir al Chatbot", use_container_width=True):
    st.switch_page("pages/chatbot.py")
