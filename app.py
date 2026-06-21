import streamlit as st
import uuid
from dotenv import load_dotenv

from graph import graph

from database import (
    create_chat,
    get_chats,
    save_message,
    load_messages,
    delete_chat,
    get_next_chat_number
)

load_dotenv()

# -----------------------------------
# Page Config
# -----------------------------------

st.set_page_config(
    page_title="LangGraph Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LangGraph Chatbot")

# -----------------------------------
# Session State
# -----------------------------------

if "current_thread" not in st.session_state:
    st.session_state.current_thread = None

# -----------------------------------
# Sidebar
# -----------------------------------

with st.sidebar:

    st.header("Chats")

    if st.button(
        "➕ New Chat",
        use_container_width=True
    ):

        thread_id = str(uuid.uuid4())

        chat_number = get_next_chat_number()

        create_chat(
            thread_id,
            f"Chat_{chat_number}"
        )

        st.session_state.current_thread = thread_id

        st.rerun()

    st.divider()

    chats = get_chats()

    for thread_id, title in chats:

        col1, col2 = st.columns([4, 1])

        # Open Chat

        with col1:

            if st.button(
                title,
                key=f"chat_{thread_id}",
                use_container_width=True
            ):

                st.session_state.current_thread = thread_id

                st.rerun()

        # Delete Chat

        with col2:

            if st.button(
                "🗑",
                key=f"delete_{thread_id}"
            ):

                delete_chat(thread_id)

                if (
                    st.session_state.current_thread
                    == thread_id
                ):
                    st.session_state.current_thread = None

                st.rerun()

# -----------------------------------
# Display Previous Messages
# -----------------------------------

if st.session_state.current_thread:

    messages = load_messages(
        st.session_state.current_thread
    )

    for role, content in messages:

        display_role = (
            "user"
            if role == "user"
            else "assistant"
        )

        with st.chat_message(display_role):

            st.markdown(content)

# -----------------------------------
# Chat Input
# -----------------------------------

prompt = st.chat_input(
    "Type your message..."
)

# -----------------------------------
# Send Message
# -----------------------------------

if (
    prompt
    and st.session_state.current_thread
):

    # Save User Message

    save_message(
        st.session_state.current_thread,
        "user",
        prompt
    )

    # LangSmith Config

    config = {
        "metadata": {
            "thread_id":
            st.session_state.current_thread
        },

        "run_name":
        st.session_state.current_thread
    }

    # Invoke Graph

    result = graph.invoke(
        {
            "thread_id":
            st.session_state.current_thread,

            "message":
            prompt
        },
        config=config
    )

    response = result["response"]

    tool_used = result.get(
        "tool_used",
        "None"
    )

    # Format Response

    if tool_used != "None":

        final_response = (
            f"🔧 **Tool Used:** {tool_used}\n\n"
            f"{response}"
        )

    else:

        final_response = response

    # Save Assistant Message

    save_message(
        st.session_state.current_thread,
        "assistant",
        final_response
    )

    st.rerun()