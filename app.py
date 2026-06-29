
"""
app.py

Main entry point of the AI Assistant.
"""

import streamlit as st

from assistant import AIAssistant
from config import APP_TITLE, PAGE_ICON, LAYOUT
from styles import load_css
from components.sidebar import render_sidebar
from components.chat import (
    render_chat_messages,
    add_user_message,
    add_assistant_message
)
from components.uploader import render_file_uploader

# --------------------------------------------------
# Configure Streamlit Page
# --------------------------------------------------

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Load Custom CSS
# --------------------------------------------------

st.markdown(load_css(), unsafe_allow_html=True)

# --------------------------------------------------
# Render Sidebar
# --------------------------------------------------

render_sidebar()

# --------------------------------------------------
# Create AI Assistant
# --------------------------------------------------

assistant = AIAssistant()

# --------------------------------------------------
# Initialize Session State
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Display Header
# --------------------------------------------------

st.title(APP_TITLE)
st.caption("Powered by Ollama")


uploaded_file = render_file_uploader()

image_path = None

if uploaded_file is not None:

    image_path = assistant.file_handler.save_file(
        uploaded_file
    )

    st.success(
        f"Uploaded: {uploaded_file.name}"
    )

    st.image(
        image_path,
        width=300
    )



# --------------------------------------------------
# Display Previous Messages
# --------------------------------------------------

render_chat_messages(st.session_state.messages)
# --------------------------------------------------
# Chat Input
# --------------------------------------------------

prompt = st.chat_input("Message AI Assistant...")

if prompt:

    # Store user message
    add_user_message(prompt)

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = ""

            placeholder = st.empty()

            for chunk in assistant.stream_response(
                st.session_state.messages
            ):

                response += chunk

                placeholder.markdown(response + "▌")

            placeholder.markdown(response)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

