import streamlit as st
from library import bucket_sort

st.set_page_config(page_title="Exercise 3")
st.header("Exercise 3 - Bucket Sort")

# ----------------------------
# Input UI
# ----------------------------
st.subheader("Enter numbers separated by commas")

numbers_input = st.text_input("Example: 5, 2, 9, 1, 7", key="input")

# ----------------------------
# Initialize session state
# ----------------------------
if "original" not in st.session_state:
    st.session_state.original = []

if "sorted" not in st.session_state:
    st.session_state.sorted = []

# ----------------------------
# Convert input string → list
# ----------------------------
def parse_input(text):
    if not text:
        return []

    return [int(x.strip()) for x in text.split(",") if x.strip().isdigit()]

# ----------------------------
# Sort function
# ----------------------------
def sort_data():
    data = parse_input(st.session_state.input)

    st.session_state.original = data
    st.session_state.sorted = bucket_sort(data)

# ----------------------------
# Clear function
# ----------------------------
def clear_data():
    st.session_state.input = ""
    st.session_state.original = []
    st.session_state.sorted = []

# ----------------------------
# Buttons
# ----------------------------
st.button("Sort", on_click=sort_data)
st.button("Clear", on_click=clear_data)

# ----------------------------
# Display
# ----------------------------
st.subheader("Original Data")
st.write(st.session_state.original)

st.subheader("Sorted Data")
st.write(st.session_state.sorted)