import streamlit as st

def render_file_uploader():
    with st.sidebar:
        return st.file_uploader(
            "Upload a file",
            type=["png", "jpg", "jpeg", "pdf", "txt", "docx"]
        )