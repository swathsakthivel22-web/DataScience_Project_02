import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("EDA Project 2")

file = st.file_uploader("Upload CSV file")

if file:
    df = pd.read_csv(file)

    st.write("### Data Preview")
    st.dataframe(df.head())

    st.write("### Basic Statistics")
    st.write(df.describe())

    st.write("### Column Names")
    st.write(df.columns)

    # Select column for visualization
    column = st.selectbox("Select column to visualize", df.columns)

    st.write("### Histogram")
    fig, ax = plt.subplots()
    df[column].hist(ax=ax)
    st.pyplot(fig)

    st.write("### Correlation Matrix")
    st.write(df.corr())
