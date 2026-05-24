import streamlit as st
import pandas as pd
import numpy as np
st.title("Greetings")
name=st.text_input("enter your name")
if name:
    st.write(f"hello,{name}")
age=st.slider("select your age",0,100,25)
st.write(f"your age is,{age}")
options=["butterscotch",
         "red velvet","chocolate","vanilla"]
choice=st.selectbox("choose your fav icecream",options)
st.write(f"your fav ice cream is",choice)
data={"Name":['john','alice'],"age":['19','19']}
df=pd.DataFrame(data)
st.write(df)