import streamlit as st
from library import bucket_sort_categories

st.title("SHEIN Category Sorter")

if "categories" not in st.session_state:
    st.session_state.categories = []

if "original" not in st.session_state:
    st.session_state.original = []

category = st.text_input(
    "Enter Clothing Category"
)

if st.button("Add Category"):

    if category != "":

        st.session_state.categories.append(category)

        st.session_state.original = (
            st.session_state.categories.copy()
        )

st.subheader("Website Categories")

for item in st.session_state.categories:
    st.write(item)

col1, col2 = st.columns(2)

with col1:

    if st.button("Sort Categories"):

        st.session_state.categories = (
            bucket_sort_categories(
                st.session_state.categories
            )
        )

with col2:

    if st.button("Restore Original"):

        st.session_state.categories = (
            st.session_state.original.copy()
        )
