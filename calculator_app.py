import streamlit as st

# Calculator functions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

# Streamlit UI
st.title("🧮 Simple Calculator")

a = st.number_input("Enter first number", value=0.0)
b = st.number_input("Enter second number", value=0.0)
op = st.selectbox("Choose operation", ["+", "-", "*", "/"])

if st.button("Calculate"):
    if op == '+':
        result = add(a, b)
    elif op == '-':
        result = subtract(a, b)
    elif op == '*':
        result = multiply(a, b)
    elif op == '/':
        result = divide(a, b)
    st.success(f"Result: {result}")
