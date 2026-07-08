
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard Kesehatan",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Dashboard Analisis Kesehatan")

uploaded_file = st.file_uploader(
    "Upload Dataset CSV",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("Dataset berhasil dibaca.")

    st.subheader("Preview Dataset")
    st.dataframe(df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Baris", df.shape[0])
    col2.metric("Jumlah Kolom", df.shape[1])
    col3.metric("Missing Value", df.isnull().sum().sum())

    st.subheader("Statistik Dataset")
    st.write(df.describe())

    numeric = df.select_dtypes(include="number").columns

    pilihan = st.selectbox("Pilih Kolom", numeric)

    fig = px.histogram(df, x=pilihan)

    st.plotly_chart(fig, use_container_width=True)
