import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite")

st.set_page_config(page_title="LLMOps", 
                   page_icon="🤖",
                   layout="centered"
)

st.title("AI SUPPORT COPILOT")
st.caption("Your AI-Powered customer support assistant")

if not API_KEY:
    st.error("Please set the GEMINI_API_KEY environment variable.")
    st.stop()


client=genai.Client(api_key=API_KEY)

question=st.text_input("Ask your question here:",
                       placeholder="Type your question here...")

if st.button("Generate Answer"):
    if question:
        with st.spinner("Generating answer..."):
            response = client.models.generate_content(
                model=MODEL,
                contents=question,
            )
            st.success("Answer generated successfully!")
            st.write(response.text)
    else:
        st.warning("Please enter a question before generating an answer.")


