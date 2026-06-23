import streamlit as st
st.image("My Makeup Vanity.jpg", use_container_width=True)
st.write("Welcome to your Ulta's Makeup vanity, where the app helps keep " \
"track of your makeup collection ")

#helps keep list from updating 
if "my_vanity_list" not in st.session_state:
    st.session_state["my_vanity_list"] = []

st.sidebar.header("Add your New Product")

#text boxes as well dropdown options
name = st.sidebar.text_input("Product Name:")
brand = st.sidebar.text_input("Brand Name:")

category = st.sidebar.selectbox("Category:", ["Face","Blush", "Lips","Eyeshadow"])
rating = st.sidebar.slider("My Rating:", min_value=1, max_value= 5, value=5)

#button to help add to vanity
add_button = st.sidebar.button("Add to Vanity")

if add_button: #seeing if user typed
    if name != "" and brand != "": #Putting both user input into a sentence
        stars = "⭐" * rating
        new_item = {
           "text": f"{brand}- {name} | {stars}", "cat": category }
       

        st.session_state["my_vanity_list"].append(new_item)
        st.sidebar.success("Added successfully!") #Adding new item to vanity
    else:
        st.sidebar.error("Please Type a Name and Brand first!")

st.header("My Current Items")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Face", "Lips", "Blush","Eyeshadow", "All items"])

with tab1:
    st.subheader("My Face Products")

    has_face = False
    for product in st.session_state["my_vanity_list"]:
        if product["cat"] == "Face":
            st.write(product["text"])
            has_face = True
    if not has_face:
        st.caption("No Face products Added yet")
with tab2:
    st.subheader("My Lip Products")

    has_lips = False
    for product in st.session_state["my_vanity_list"]:
        if product["cat"] == "Lips":
            st.write(product["text"])
            has_lips = True
    if not has_lips:
        st.caption("No Lip product has been added yet.")
with tab3:
    has_blush = False
    st.subheader("My Blush Products")
    for product in st.session_state["my_vanity_list"]:
        if product["cat"] == "Blush":
            st.write(product["text"])
            has_blush = True
    if not has_blush:
        st.caption("No blush product has been added yet.")
with tab4:
    has_eyeshadow = False
    st.subheader("My Eyeshadow Products")
    for product in st.session_state["my_vanity_list"]:
        if product["cat"] == "Eyeshadow":
            st.write(product["text"])
            has_eyeshadow = True
    if not has_eyeshadow:
        st.caption("No eyeshadow product has been added yet.")
with tab5:
    has_all = False
    st.subheader("All Products")
    for product in st.session_state["my_vanity_list"]:
        st.write(product["text"])
        has_all = True
    if not has_all:
        st.caption("my vanity is empty, please add some products to your vanity!")
        
if st.button("Clear All Items"):

    st.session_state["my_vanity_list"] = []
    st.rerun() #REFRESHES WEBSITE

