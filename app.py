import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv


from google import genai

client = genai.Client()

for model in client.models.list():
    print(model.name)

# Load API Key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=api_key)

#model = genai.GenerativeModel("gemini-1.5-flash")
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("My First LLM Chatbot")

user_input = st.text_input("Ask me anything")

if st.button("Send"):

    if user_input:

        response = model.generate_content(user_input)

        st.write("### Response")

        st.write(response.text)