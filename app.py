import streamlit as st

st.title("Practicar Inglés 🇺🇸")
st.write("Aquí vamos a practicar inglés")




if st.button("🇺🇸 Ir a Practicar", use_container_width=True):
    st.switch_page("pages/practica.py")

if st.button("🤖 Ir al Chatbot", use_container_width=True):
    st.switch_page("pages/chatbot.py")
