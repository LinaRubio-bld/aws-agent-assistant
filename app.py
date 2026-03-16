import streamlit as st
from bedrock_client import call_bedrock

st.title("AWS Cloud Practitioner Assistant")

# historial
if "messages" not in st.session_state:
    st.session_state.messages = []

# mostrar historial
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Ask something about AWS...")

if user_input:

    # guardar pregunta
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # llamar modelo
    response = call_bedrock(st.session_state.messages)

    # guardar respuesta
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    st.chat_message("assistant").write(response)