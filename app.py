import streamlit as st
from backend.memory import get_chat_history, add_message
from backend.gemini_client import generate_response

st.set_page_config(page_title="MindCare AI", page_icon="🧠")

st.title("🧠 MindCare AI")
st.write("Your mental wellness companion")

st.warning("This chatbot provides emotional support but is not a substitute for professional medical advice.")

history = get_chat_history()

for msg in history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("How are you feeling today?")

if user_input:
    add_message("user", user_input)

    with st.chat_message("user"):
        st.write(user_input)

    with st.spinner("Thinking..."):
        response = generate_response(history, user_input)

    add_message("assistant", response)

    with st.chat_message("assistant"):
        st.write(response)