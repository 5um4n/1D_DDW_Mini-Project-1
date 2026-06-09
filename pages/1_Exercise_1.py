import streamlit as st
from datetime import datetime
from library import *
# gen_random_int, create_string, my_sort

st.set_page_config(
    page_title="Exercise 1"
)

st.header("Exercise 1")



def generate():
    # TODO: Task 1
    #
    seed = int(datetime.now().timestamp())

    # replace the None to call the gen_random_int() function
    array: list[int] = gen_random_int(10, seed)

    # call create_string() function to convert the list to a single string
    array_str: str = create_string(array)

    # store into session_state
    st.session_state['numbers'] = array_str





def sort_generated_numbers():
    # TODO: Task 2
    #
    # Retrieves the generated number from the session_state
    numbers: str = st.session_state.numbers

    # Write code to create a list of integers
    # Turn the string back into a list of ints so we can actually sort it
    # Splitting by spaces (change to ',' if the string is comma-separated)
    
    numbers = numbers.rstrip(".")
    array_int = [int(x.strip()) for x in numbers.split(",")]

    # Sort the list using my_sort() function
    sorted_array = my_sort(array_int)

    # convert the list to a single string by calling create_string() funcation
    array_str: str = create_string(sorted_array)

    # store in session_state
    st.session_state['sorted_numbers'] = array_str


def clear():
    st.session_state['numbers'] = ""
    st.session_state['sorted_numbers'] = ""


if 'numbers' not in st.session_state:
    st.session_state.numbers = ""

if 'sorted_numbers' not in st.session_state:
    st.session_state.sorted_numbers = ""

st.button("Generate", on_click=generate)

st.write("Generated Numbers:", st.session_state['numbers'])



# TODO: Task 3
#
# Write code to create a button called "Sort" and
# bind it to sort_generated_numbers() function
st.button("Sort", on_click=sort_generated_numbers)

# Write a code to display the sorted numbers in this format:
# Sorted Numbers: list of numbers
# use session_state called sorted_numbers to pass the data
st.write("Sorted Numbers:", st.session_state['sorted_numbers'])

# this code is provided to clear the page
st.button("Clear", on_click=clear)
