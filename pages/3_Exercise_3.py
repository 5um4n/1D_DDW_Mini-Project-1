import streamlit as st
from library import bucket_sort, classify_item

st.title("˚˖𓍢ִ໋❀ 𝒮𝐻𝐼𝒩𝐸 𝒮𝑜𝓇𝓉𝒾𝓃𝑔 𝐻𝒶𝓉 ˚˖𓍢ִ໋❀")


if "current_items" not in st.session_state:
    st.session_state.current_items = []

item_name = st.text_input("(っ◔◡◔)っ ♥ Enter your clothing item: ♥")

def is_valid_input(name):
    return name.replace(" ", "").isalpha()

if st.button("Add Item"):
    if not item_name.strip():
        st.warning("Please enter a clothing item.")
    elif not is_valid_input(item_name.strip()):
        st.warning("Only letters and spaces are allowed.")
    else:
        demographic, category, subcategory = classify_item(item_name)
        if category == "Others":
            st.warning("Item not recognized as clothing.")
        else:
            new_item = {
                "name": item_name.strip(),
                "demographic": demographic,
                "category": category,
                "subcategory": subcategory
            }
            is_duplicate = any(
                existing["name"].lower() == new_item["name"].lower()
                for existing in st.session_state.current_items
            )
            if is_duplicate:
                st.warning("Duplicate item not allowed.")
            else:
                st.session_state.current_items.append(new_item)

if st.button("Sort"):
    st.session_state.current_items = bucket_sort(st.session_state.current_items)

if st.button("Clear All"):
    st.session_state.current_items = []

if st.session_state.current_items:
    st.subheader("𝑭𝒊𝒏𝒅 𝒚𝒐𝒖𝒓 𝑺𝒕𝒚𝒍𝒆 𝑯𝒊𝒆𝒓𝒂𝒓𝒄𝒉𝒚 𝒃𝒆𝒍𝒐𝒘:")
    current_demo = None
    current_cat = None
    current_sub = None

    for item in st.session_state.current_items:
        if item["demographic"] != current_demo:
            current_demo = item["demographic"]
            st.markdown(f"### {current_demo}")
            current_cat = None
            current_sub = None

        if item["category"] != current_cat:
            current_cat = item["category"]
            st.markdown(f"**{current_cat}**")
            current_sub = None

        if item["subcategory"] != current_sub:
            current_sub = item["subcategory"]
            st.markdown(f"*{current_sub}*")

        st.write(f"- {item['name']}")

