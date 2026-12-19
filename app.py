import streamlit as st
import groq as Groq
st.set_page_config(page_title = "myapp_llm", layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Fiza")
st.caption("This application generates Questions and Answers for Interviews")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
model = st.select.box("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"])
key = st.secrets['GROQ_API_KEY']
