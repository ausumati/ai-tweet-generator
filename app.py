import streamlit as st
from logic import analyze_and_generate

# This sets the page title in the browser tab
st.set_page_config(page_title="AI Tweet Generator", page_icon="🤖")

st.title("🤖 AI Tweet Generator")
st.write("Create tweets for any brand instantly")

# These are the input boxes (The Input Layer)
brand_name = st.text_input("Brand Name")
industry = st.selectbox("Industry", ["Technology", "Fashion", "Food", "Other"])
objective = st.text_input("Campaign Objective")
details = st.text_area("Product Details")

# This is the button that starts the AI
if st.button("Generate AI Tweets 🚀"):
    if not details:
        st.warning("Please provide some brand details.")
    else:
        with st.spinner("Analyzing and generating..."):
            # This calls the logic you pasted in logic.py
            output = analyze_and_generate(brand_name, industry, objective, details)
            st.markdown("---")
            st.markdown(output)