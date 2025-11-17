import streamlit as st
import os
from google import genai

st.title("Gemini Chat")


api_key = "AIzaSyBXcTYcx8rZOrft9SZjYtU_mOaB1K2vhY0"  




client = genai.Client(api_key=api_key)


user_input = st.text_input("Enter your message:")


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