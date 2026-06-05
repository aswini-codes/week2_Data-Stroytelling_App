import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(page_title="Data Storytelling App", layout="wide")

# Title
st.title("📖 Data Storytelling App - Superstore Sales Analysis")

# Load Dataset
df = pd.read_csv("superstore.csv", encoding="latin1")


# Dataset Introduction
st.header("📌 Dataset Introduction")

st.write("""
The Superstore dataset contains information about sales,
profit, customers, categories, and regions.

This project uses data storytelling to uncover business insights
and identify opportunities for growth.
""")

# EDA
st.header("📊 Exploratory Data Analysis (EDA)")

st.write("Dataset Shape:", df.shape)

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Missing Values")
st.write(df.isnull().sum())

# KPIs
st.header("📈 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"${df['Sales'].sum():,.0f}"
)

col2.metric(
    "Total Profit",
    f"${df['Profit'].sum():,.0f}"
)

col3.metric(
    "Total Orders",
    len(df)
)

# Visualization 1
st.subheader("Sales by Region")

sales_region = df.groupby("Region")["Sales"].sum().reset_index()

fig1 = px.bar(
    sales_region,
    x="Region",
    y="Sales",
    title="Sales by Region"
)

st.plotly_chart(fig1)

# Visualization 2
st.subheader("Sales Distribution Histogram")

fig3 = px.histogram(
    df,
    x="Sales",
    nbins=30,
    title="Sales Distribution"
)

st.plotly_chart(fig3)
# Visualization 3
st.subheader("Sales by Category")

fig3 = px.pie(
    df,
    names="Category",
    values="Sales",
    title="Sales by Category"
)

st.plotly_chart(fig3)

# Visualization 4
st.subheader("Sales vs Profit")

fig4 = px.scatter(
    df,
    x="Sales",
    y="Profit",
    color="Category",
    title="Sales vs Profit"
)

st.plotly_chart(fig4)

# Visualization 5
st.subheader("Profit by Category")

profit_category = (
    df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig5 = px.bar(
    profit_category,
    x="Category",
    y="Profit",
    title="Profit by Category"
)

st.plotly_chart(fig5)

# Insights
st.header("🔍 Insights and Findings")

st.write("""
1. Some regions contribute more sales than others.
2. Technology products generate strong profits.
3. Higher sales do not always lead to higher profit.
4. Product categories perform differently.
5. Regional performance varies significantly.
""")

# Conclusion
st.header("✅ Conclusion and Recommendations")

st.success("""
The Superstore dataset provides valuable business insights.
Organizations can improve performance by focusing on profitable
categories, optimizing regional strategies, and reducing losses
from low-performing products.
""")