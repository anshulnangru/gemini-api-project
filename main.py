import streamlit as st
import os
from google import genai

st.title("Gemini Chat")

# Get API key - Replace with your actual API key for local testing
api_key = "AIzaSyBXcTYcx8rZOrft9SZjYtU_mOaB1K2vhY0"  # Paste your Gemini API key here



# Initialize client
client = genai.Client(api_key=api_key)

# Input
user_input = st.text_input("Enter your message:")

# Generate button
if st.button("Send"):
    if user_input:
        with st.spinner("Generating..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.0-flash-001",
                    contents=user_input
                )
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("Please enter a message.")