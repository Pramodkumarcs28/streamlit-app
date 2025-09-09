import streamlit as st
import time


st.set_page_config(page_title="My Streamlit App", page_icon="🚀")


placeholder = st.empty() 
placeholder.markdown("<h2 style='text-align:center; color:blue;'>Welcome to my Streamlit 🚀</h2>", unsafe_allow_html=True)


time.sleep(2)


placeholder.empty() 

st.subheader("📒 Notes")
st.write("Here are my study notes: [Click to view] https://onlinenotepad.org/notepad") 

st.subheader("▶️ YouTube Link")
st.write("Watch the video here: [Click to open YouTube] https://youtu.be/A603-ZTBh8o?si=EUfRNtCV6etHinTI")  
