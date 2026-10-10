import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.title("Settings")
        st.caption("Local AI Assistant")

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.info("Powered by Ollama")