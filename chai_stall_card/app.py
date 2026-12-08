#import streamlit as st

#st.title("Hello, Streamlit")
#st.write("My name is Vishnu Tejani")

import streamlit as st
import datetime

st.title("Chai Junction")

st.header("Menu")

st.markdown("""
- **Masala Chai - ₹20**
- **Ginger Chai - ₹25**
- Regular Chai - ₹10
- Elaichi Chai - ₹20
- Coffee - ₹30
- Bun Maska - ₹35
""")

st.write("Opening Hours: 7:00 AM to 10:00 PM")

st.write("Last updated:",
         datetime.datetime.now().strftime("%H:%M:%S"))

st.caption("Fresh Chai, Fresh Mood!")