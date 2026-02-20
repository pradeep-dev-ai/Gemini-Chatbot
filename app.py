import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API Key
api_key = os.getenv("gemini_api_key")

# Initialize client once
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)

client = st.session_state.client

# System Prompt
system_prompt = """You are an expert in Generative AI and recent trends.
Answer queries about Generative AI internships in at most 2 sentences."""

st.title("Gemini Chatbot")
st.write("Type your message below to chat with the model.")

# Create chat session once
if "chat_session" not in st.session_state:
    st.session_state.chat_session = client.chats.create(
        model="gemini-2.5-flash",
        config=genai.types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )

# Store messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for role, text in st.session_state.messages:
    if role == "user":
        st.markdown(f"**You:** {text}")
    else:
        st.markdown(f"**Bot:** {text}")

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    chat = st.session_state.chat_session
    response = chat.send_message(user_input)

    bot_reply = response.text
    st.session_state.messages.append(("bot", bot_reply))

    st.rerun()