
import streamlit as st
import pandas as pd

st.title("📊 Pandas Practice App")

st.write("This Streamlit app is created from my Pandas project")

# Sample pandas dataframe
data = {
    "Name": ["Aman", "Riya", "Tanu"],
    "Marks": [85, 92, 78]
}

df = pd.DataFrame(data)

st.subheader("Student Data")
st.dataframe(df)
