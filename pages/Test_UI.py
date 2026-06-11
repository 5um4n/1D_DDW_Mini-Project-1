import streamlit as st
from library import bucket_sort

products = [
    {
        "name": "Floral Maxi Dress",
        "category": "Women's Dress",
        "category_code": 1
    },
    {
        "name": "Mini Party Dress",
        "category": "Women's Dress",
        "category_code": 1
    },
    {
        "name": "Cargo Pants",
        "category": "Women's Bottoms",
        "category_code": 2
    },
    {
        "name": "Pleated Skirt",
        "category": "Women's Bottoms",
        "category_code": 2
    },
    {
        "name": "Crop Top",
        "category": "Women's Tops",
        "category_code": 3
    },
    {
        "name": "Ribbed Tank Top",
        "category": "Women's Tops",
        "category_code": 3
    },
    {
        "name": "Graphic Hoodie",
        "category": "Women's Sweatshirt & Hoodies",
        "category_code": 4
    },
    {
        "name": "Oversized Hoodie",
        "category": "Women's Sweatshirt & Hoodies",
        "category_code": 4
    }
]


st.title("Clothing Browser")

if "products" not in st.session_state:
    st.session_state.products = products.copy()

if "original" not in st.session_state:
    st.session_state.original = products.copy()

st.subheader("Products")

for product in st.session_state.products:

    st.write(
        f"**{product['name']}**"
    )

    st.write(
        f"Category: {product['category']}"
    )

    st.write("---")


col1, col2 = st.columns(2)

with col1:

    if st.button("Sort by Category"):

        # Extract category codes
        codes = []

        for product in st.session_state.products:
            codes.append(product["category_code"])

        # Sort codes using Bucket Sort
        sorted_codes = bucket_sort(codes)

        # Rebuild sorted product list
        sorted_products = []

        used_indices = []

        for code in sorted_codes:

            for index in range(
                len(st.session_state.products)
            ):

                product = st.session_state.products[index]

                if (
                    product["category_code"] == code
                    and index not in used_indices
                ):

                    sorted_products.append(product)
                    used_indices.append(index)
                    break

        st.session_state.products = sorted_products

with col2:

    if st.button("Reset"):

        st.session_state.products = (
            st.session_state.original.copy()
        )
        
