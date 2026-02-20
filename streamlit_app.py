import streamlit as st
from main_agent2 import run_agent   # or your main execution function

st.set_page_config(page_title="Multi-Agent Support AI", layout="wide")

st.title("🤖 Multi-Agent Customer Support AI")

user_input = st.text_area("Enter customer query")

if st.button("Process"):
    if user_input:
        with st.spinner("Agents collaborating..."):
            response = run_agent(user_input)
        st.success("Response Generated")
        st.write(response)