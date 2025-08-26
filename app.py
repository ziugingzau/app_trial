import streamlit as st

st.title("Hello World App 🎉")
st.write("This is a simple Streamlit app running in the browser!")

# Example: simple calculator
a = st.number_input("Enter a number:", value=0)
b = st.number_input("Enter another number:", value=0)

st.write("Sum:", a + b)