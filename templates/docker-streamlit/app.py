import streamlit as st

st.title("Hello from Hugging Face Spaces")
st.write("This is a minimal Streamlit app running in a Docker Space.")
name = st.text_input("What is your name?")
if name:
    st.success(f"Hello, {name}!")
