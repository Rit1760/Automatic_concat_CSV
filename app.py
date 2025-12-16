import streamlit as st
import pandas as pd

st.title("CSV Merge Automation")

uploaded_files = st.file_uploader(
    "Upload 2 CSV files",
    type=["csv"],
    accept_multiple_files=True
)

if uploaded_files and len(uploaded_files) == 2:
    df_list = []

    for file in uploaded_files:
        df = pd.read_csv(file)
        df_list.append(df)

    merged_df = pd.concat(df_list, ignore_index=True)

    st.success("Files merged successfully ")
    st.write(merged_df)

    st.bar_chart(merged_df.select_dtypes(include="number"))

    csv = merged_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Merged CSV",
        data=csv,
        file_name="merged_file.csv",
        mime="text/csv"
    )

elif uploaded_files:
    st.warning("Please upload exactly 2 CSV files")