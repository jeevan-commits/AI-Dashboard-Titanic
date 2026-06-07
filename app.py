import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Dashboard - Titanic", layout="wide")

st.title("🚢 Titanic AI Dashboard")

# Dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# Data Cleaning
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Sidebar Filter
st.sidebar.header("Filters")
selected_gender = st.sidebar.multiselect(
    "Select Gender",
    df["Sex"].unique(),
    default=df["Sex"].unique()
)

filtered_df = df[df["Sex"].isin(selected_gender)]

# Dataset Overview
st.subheader("Dataset Overview")
st.write(filtered_df.head())

# KPI Cards
st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Passengers", len(filtered_df))

with col2:
    st.metric("Survived", filtered_df["Survived"].sum())

with col3:
    st.metric("Average Age", round(filtered_df["Age"].mean(), 2))

with col4:
    st.metric("Average Fare", round(filtered_df["Fare"].mean(), 2))

# Visualization 1
st.subheader("Survival Count")
fig1 = px.histogram(filtered_df, x="Survived")
st.plotly_chart(fig1, use_container_width=True)

# Visualization 2
st.subheader("Passenger Class Distribution")
fig2 = px.pie(filtered_df, names="Pclass")
st.plotly_chart(fig2, use_container_width=True)

# Visualization 3
st.subheader("Age Distribution")
fig3 = px.histogram(filtered_df, x="Age")
st.plotly_chart(fig3, use_container_width=True)

# Visualization 4
st.subheader("Fare Distribution")
fig4 = px.box(filtered_df, y="Fare")
st.plotly_chart(fig4, use_container_width=True)

# Visualization 5
st.subheader("Gender vs Survival")
fig5 = px.histogram(
    filtered_df,
    x="Sex",
    color="Survived"
)
st.plotly_chart(fig5, use_container_width=True)