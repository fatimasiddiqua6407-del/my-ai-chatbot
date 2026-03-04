import streamlit as st
import os
from PIL import Image
from dotenv import load_dotenv
import sys

# Backend ko path mein shamil karna
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.main import setup_gemini

# .env se key load karna
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Page Layout
st.set_page_config(page_title="Bakar AI Bot", layout="centered")

# CSS Load karna
with open("frontend/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("🚀 My Smart AI Assistant")

# Model setup
model = setup_gemini(API_KEY)

# Memory (Chat History) Setup
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Sidebar for Image Upload
with st.sidebar:
    st.header("📸 Multimedia")
    uploaded_file = st.file_uploader("Image upload karein", type=["jpg", "png", "jpeg"])
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Selected Image", use_container_width=True)

# Display History
for message in st.session_state.chat_session.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Chat Input & Streaming Logic
if prompt := st.chat_input("Yahan likhein..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_text = ""
        
        # Image + Text processing
        content = [prompt, img] if uploaded_file else prompt
        
        # Streaming response
        response = st.session_state.chat_session.send_message(content, stream=True)
        for chunk in response:
            if chunk.text:
                full_text += chunk.text
                placeholder.markdown(full_text + " ▌")
        
        placeholder.markdown(full_text)