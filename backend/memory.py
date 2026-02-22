import streamlit as st

def get_chat_history():
    if "history" not in st.session_state:
        st.session_state.history = []
    return st.session_state.history

def add_message(role, content):
    history = get_chat_history()
    history.append({"role": role, "content": content})