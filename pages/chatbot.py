import streamlit as st

st.title("Mi Chatbot 🤖")
st.write("Hola señor, soy su chatbot. Escríbame algo.")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

for m in st.session_state.mensajes:
    st.chat_message(m["quien"]).write(m["texto"])

if pregunta := st.chat_input("Escríbame aquí..."):
    st.session_state.mensajes.append({"quien": "user", "texto": pregunta})
    st.session_state.mensajes.append({"quien": "assistant", "texto": "Le entendí señor, usted me dijo: " + pregunta})
    st.rerun()

st.page_link("app.py", label="⬅️ Volver a Inicio")
st.page_link("pages/practica.py", label="Ir a Practicar 🇺🇸")
