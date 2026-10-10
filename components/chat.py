import streamlit as st

def render_chat_messages(messages):
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def add_user_message(prompt):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

def add_assistant_message(response):
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })