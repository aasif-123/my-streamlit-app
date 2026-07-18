import streamlit as st

st.set_page_config(page_title="My First App", page_icon="🚀")

st.title("🚀 Welcome!")
st.write("Congratulations! Your Streamlit app is live.")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello, {name}! 👋")
