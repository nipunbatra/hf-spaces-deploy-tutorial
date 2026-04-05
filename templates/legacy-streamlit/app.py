import streamlit as st

st.title("Legacy Streamlit Space")
st.write("This example uses the built-in Streamlit SDK on Hugging Face Spaces.")
topic = st.selectbox("Pick a topic", ["Python", "Streamlit", "Deployment"])
st.write(f"You picked: {topic}")
