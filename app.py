import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers (metadata.csv)")

@st.cache_data
def load_data():
    return pd.read_csv("metadata.csv")

try:
    df = load_data()
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year

    # Year filter
    min_year, max_year = int(df["year"].min()), int(df["year"].max())
    year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

    filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
    st.write(f"Showing {len(filtered)} papers")

    # Publications per year
    year_counts = filtered["year"].value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.bar(year_counts.index, year_counts.values, color="coral")
    ax.set_title("Publications by Year")
    st.pyplot(fig)

    # Show sample of data
    st.dataframe(filtered[["title", "authors", "journal", "year"]].head(10))

except Exception as e:
    st.error(f"Error loading data: {e}")
