import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chatbot import create_chatbot

# ── Page config ──────────────────────────────────────────
st.set_page_config(
    page_title="AI & ML Tutor Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI & ML Learning Assistant")
st.caption("Ask me anything about AI, Machine Learning, Deep Learning, or Python libraries!")

# ── Initialize chatbot and chat history in session state ─
if "bot" not in st.session_state:
    st.session_state.bot = create_chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": (
            "Hello! 👋 Welcome to the AI & ML Learning Assistant.\n\n"
            "Ask me about AI, ML, Deep Learning, Algorithms, Data Science, "
            "or Python libraries. Type **help** to see all topics!"
        )}
    ]

# ── Display chat history ──────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Handle new user input ────────────────────────────────
if user_input := st.chat_input("Type your question here..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get bot response
    response = st.session_state.bot.get_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)