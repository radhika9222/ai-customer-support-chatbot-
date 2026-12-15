
import streamlit as st
from chatbot import get_response

# Page configuration
st.set_page_config(
    page_title="AI Customer Support Chatbot",
    page_icon="🤖"
)

# Application title
st.title("🤖 AI Customer Support Chatbot")

st.write("Welcome! Ask me anything about customer support.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your question here...")

if user_input:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get chatbot response
    response = get_response(user_input)

    # Store chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
