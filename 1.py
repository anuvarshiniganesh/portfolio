import streamlit as st

# Page config
st.set_page_config(page_title="Anuvarshini", page_icon="🌟")

# Sidebar
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Home", "About", "Activities", "Call_details"])

# Home
if menu == "Home":
    st.title("INNOVATION")
    st.subheader("Aspiring Full Stack Developer")
    st.write("Welcome to my Streamlit portfolio!")

# About
elif menu == "About":
    st.header("About Me")
    st.write("""
    - Beginner Full Stack Developer  
    - Learning Python, C, Streamlit  
    - Interested in Web & App Development  
    """)

# Projects
elif menu == "Activities":
    st.header("Projects")
    st.write("Student Feedback System")
    st.write("Travel Content App")
    st.write("GitHub Portfolio Website")

# Contact
elif menu == "Call_details":
    st.header(" Contact Me")
    email = st.text_input("Enter your email")
    msg = st.text_area("Message")

    if st.button("Send"):
        st.success("Message sent successfully ")