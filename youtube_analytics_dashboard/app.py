import streamlit as st
import pandas as pd

st.title("📊 YouTube Analytics Dashboard")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    df["Views"] = pd.to_numeric(df["Views"])
    df["Likes"] = pd.to_numeric(df["Likes"])
    df["Comments"] = pd.to_numeric(df["Comments"])

    st.subheader("📁 Raw Data")
    st.dataframe(df)

    st.subheader("📈 Basic Analytics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Views", df["Views"].sum())
    col2.metric("Total Likes", df["Likes"].sum())
    col3.metric("Total Comments", df["Comments"].sum())

    st.subheader("📊 Top 5 Videos")
    top_videos = df.sort_values(by="Views", ascending=False).head(5)
    st.bar_chart(top_videos.set_index("Title")["Views"])