import streamlit as st

# App title
st.title("My First Streamlit App 🚀")

# Text
st.write("Welcome to my Streamlit application!")

# User input
name = st.text_input("Enter your name")

if name:
    st.success(f"Hello, {name}! 👋")

# Slider
age = st.slider("Select your age", 1, 100, 25)
st.write(f"Your age is: {age}")

# Button
if st.button("Click Me"):
    st.balloons()

# Sidebar
st.sidebar.header("Sidebar")
option = st.sidebar.selectbox(
    "Choose an option",
    ("Home", "About", "Contact")
)
