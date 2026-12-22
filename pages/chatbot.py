import streamlit as st
import google.generativeai as genai

st.title("Mi Chatbot 🤖")

# Conectamos el cerebro
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.0-flash")

st.write("Hola señor, ya tengo cerebro. Pregúnteme lo que quiera.")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

for m in st.session_state.mensajes:
    st.chat_message(m["quien"]).write(m["texto"])

if pregunta := st.chat_input("Escríbame aquí..."):
    st.session_state.mensajes.append({"quien": "user", "texto": pregunta})
    st.chat_message("user").write(pregunta)

    with st.chat_message("assistant"):
        with st.spinner("Estoy pensando..."):
            respuesta = model.generate_content(
                "Responde como un amigo chileno amable, respetuoso, que le dice señor al usuario, con humor suave y explicaciones simples. Pregunta: " + pregunta
            )
            st.write(respuesta.text)
            st.session_state.mensajes.append({"quien": "assistant", "texto": respuesta.text})

st.page_link("app.py", label="⬅️ Volver a Inicio")
st.page_link("pages/practica.py", label="Ir a Practicar 🇺🇸")
