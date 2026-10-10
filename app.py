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
    add_assistant_message,
)
from components.uploader import render_file_uploader


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded",
)

st.markdown(load_css(), unsafe_allow_html=True)


# --------------------------------------------------
# Initialize Session State
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_file_path" not in st.session_state:
    st.session_state.uploaded_file_path = None

if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None


# --------------------------------------------------
# Sidebar and AI Assistant
# --------------------------------------------------

render_sidebar()


@st.cache_resource
def get_assistant():
    return AIAssistant()


assistant = get_assistant()


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title(APP_TITLE)
st.caption("Powered by Ollama")


# --------------------------------------------------
# File Upload
# --------------------------------------------------

uploaded_file = render_file_uploader()

if uploaded_file is not None:
    file_key = f"{uploaded_file.name}_{uploaded_file.size}"

    try:
        # Save only when a new file is selected
        if file_key != st.session_state.last_uploaded_file:
            saved_path = assistant.file_handler.save_file(
                uploaded_file
            )

            st.session_state.uploaded_file_path = saved_path
            st.session_state.last_uploaded_file = file_key

        saved_path = st.session_state.uploaded_file_path

        if saved_path and assistant.file_handler.is_image(saved_path):
            st.image(uploaded_file, width=350)
            st.caption(
                "Image uploaded. Ask a question about it below."
            )

    except Exception as e:
        st.error(f"File upload failed: {e}")


# --------------------------------------------------
# Restore Uploaded Image Path
# --------------------------------------------------

current_image_path = st.session_state.uploaded_file_path

# Use only image paths for image analysis
if (
    current_image_path
    and not assistant.file_handler.is_image(current_image_path)
):
    current_image_path = None


# --------------------------------------------------
# Display Chat History
# --------------------------------------------------

render_chat_messages(st.session_state.messages)


# --------------------------------------------------
# Chat Input
# --------------------------------------------------

prompt = st.chat_input(
    "Ask about your image or send a message..."
)

if prompt:

    # Save and display the user's message
    add_user_message(prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate the assistant response
    with st.chat_message("assistant"):

        try:
            with st.spinner("Thinking..."):

                # IMAGE QUESTION
                if current_image_path:
                    response = assistant.analyze_image(
                        current_image_path,
                        prompt,
                    )

                    st.markdown(response)

                # NORMAL TEXT QUESTION
                else:
                    response = ""
                    placeholder = st.empty()

                    for chunk in assistant.stream_response(
                        st.session_state.messages
                    ):
                        if chunk:
                            response += chunk
                            placeholder.markdown(
                                response + "▌"
                            )

                    if response:
                        placeholder.markdown(response)
                    else:
                        st.warning(
                            "The model returned an empty response."
                        )

                # Save assistant response
                if response and response.strip():
                    add_assistant_message(response)

        except Exception as e:
            st.error("Could not generate the response.")
            st.code(str(e))

            st.info(
                "Check the Ollama server, model compatibility, "
                "and image-analysis configuration."
            )
