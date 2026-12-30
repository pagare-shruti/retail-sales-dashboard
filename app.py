from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent


def project_file(filename: str) -> Path:
    for path in (PROJECT_DIR / "outputs" / filename, PROJECT_DIR / filename):
        if path.is_file():
            return path
    raise FileNotFoundError(f"Required project file not found: {filename}")


st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
df = pd.read_csv(project_file("cleaned_data.csv"))
st.title("Retail Sales Performance Dashboard")

for col in ["Region", "Product_Category"]:
    pick = st.sidebar.multiselect(col, sorted(df[col].unique()))
    if pick:
        df = df[df[col].isin(pick)]

a, b, c = st.columns(3)
a.metric("Revenue (crore)", f"{df.Revenue.sum()/1e7:,.1f}")
b.metric("Units sold", f"{df.Units_Sold.sum():,}")
c.metric("Avg store rating", f"{df.Store_Rating.mean():.2f}")

st.subheader("Monthly revenue")
st.line_chart(df.groupby("Month").Revenue.sum())
for col in ["Product_Category", "Store_Location", "Payment_Mode"]:
    st.subheader("Revenue by " + col.replace("_", " "))
    st.bar_chart(df.groupby(col).Revenue.sum())
st.subheader("A/B test results (full data)")
st.dataframe(pd.read_csv(project_file("ab_tests.csv")))
