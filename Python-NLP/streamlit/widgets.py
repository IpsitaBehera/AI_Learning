import streamlit as st
import pandas as pd

st.title("Stramlit Widgets")
name = st.text_input("Enter your name", "Type Here ...")

age =st.slider("Enter your age", 1, 100, 25)

st.write(f"Hello {name}, you are {age} years old.")
option = ['java', 'python', 'c++', 'c#']
language = st.selectbox("Select your favorite programming language", option)
st.write(f"Your favorite programming language is {language}.")

if(name):
    st.write(f"Hello {name}, you are {age} years old.")


data ={
    "name": ["Alice", "Bob", "Charlie", "David"],
    "age": [25, 30, 35, 40],
    "city": ["New York", "Los Angeles", "Chicago", "Houston"]
}

df=pd.DataFrame(data)
df.to_csv("data.csv", index=False)
st.write(df)

uploader = st.file_uploader("Upload a CSV file", type=["csv"])


if uploader is not None:
    df = pd.read_csv(uploader)
    st.write(df)