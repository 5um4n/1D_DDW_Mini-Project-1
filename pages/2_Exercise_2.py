import streamlit as st
from library import create_string, my_sort

st.set_page_config(
    page_title="Exercise 2"
)

st.header("Exercise 2")



def sort_numbers():
    # check if input exists
    if "numbers" not in st.session_state or not st.session_state.numbers:
        return  # do nothing if empty / not generated

    numbers: str = st.session_state.numbers

    str_list = numbers.split(",")

    array_int: list[int] = []

    for i in str_list:
        i = i.strip()
        if i:
            try:
                array_int.append(int(i))
            except ValueError:
                continue  # ignore invalid entries

    sorted_array = my_sort(array_int)

    array_str = create_string(sorted_array)

    st.session_state['sorted_numbers'] = array_str



def clear():
    st.session_state['numbers'] = ""
    st.session_state['sorted_numbers'] = ""

if 'numbers' not in st.session_state:
    st.session_state.numbers = ""

if 'sorted_numbers' not in st.session_state:
    st.session_state.sorted_numbers = ""

st.text_input("Enter integers separated by comma:", key="numbers")

# TODO: Task 2
#
# Create a button which calls sort_numbers when it is clicked.
st.button("Sort Numbers", on_click=sort_numbers)

# Display the sorted_numbers from the session_state in this format:
# Sorted Numbers: ...
st.write(f"Sorted Numbers: {st.session_state['sorted_numbers']}")

# Create a button which calls clear() when it is clicked
st.button("Clear", on_click=clear)

