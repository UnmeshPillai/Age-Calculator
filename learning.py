import streamlit as st
import datetime
from datetime import date

import os
st.title("AGE CALCULATOR")
st.subheader("Calculate your age accurately")
today = date.today()
st.write(f"today is {today}")
current_year = today.year

birth_date = st.date_input("Please enter your date of birth", min_value=date(1500,1,1))

year = birth_date.year
age = current_year - year
st.write(f"You are {age} years old.")