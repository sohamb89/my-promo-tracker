import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="Promotion Tracker", layout="centered")

st.title("📱 Social Media Promotion Tracker")
st.write("Submit your daily promotion details below.")

# Form toiri
with st.form("promo_form", clear_on_submit=True):
    date_today = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    col1, col2 = st.columns([1, 3])
    
    # Facebook Section
    with col1:
        fb_done = st.checkbox("Facebook")
    with col2:
        fb_content = st.text_input("FB Content Detail", key="fb")
        
    st.divider()
    
    # Instagram Section
    col1, col2 = st.columns([1, 3])
    with col1:
        ig_done = st.checkbox("Instagram")
    with col2:
        ig_content = st.text_input("IG Content Detail", key="ig")
        
    st.divider()
    
    # YouTube Section
    col1, col2 = st.columns([1, 3])
    with col1:
        yt_done = st.checkbox("YouTube")
    with col2:
        yt_content = st.text_input("YT Content Detail", key="yt")

    # Submit Button
    submitted = st.form_submit_button("Save to Excel")

if submitted:
    file_name = "Promotion_Data.xlsx"
    
    new_entry = {
        "Date": [date_today],
        "FB Status": ["Done" if fb_done else "Pending"],
        "FB Content": [fb_content],
        "IG Status": ["Done" if ig_done else "Pending"],
        "IG Content": [ig_content],
        "YT Status": ["Done" if yt_done else "Pending"],
        "YT_Content": [yt_content]
    }
    
    new_df = pd.DataFrame(new_entry)

    # Excel-e save kora
    if os.path.exists(file_name):
        old_df = pd.read_excel(file_name)
        final_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        final_df = new_df
        
    final_df.to_excel(file_name, index=False)
    st.success("Data successfully saved to Excel!")

# Excel download korar option (Optional)
if os.path.exists("Promotion_Data.xlsx"):
    with open("Promotion_Data.xlsx", "rb") as f:
        st.download_button("📥 Download Excel File", f, file_name="Promotion_Data.xlsx")
