import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers using metadata from the CORD-19 dataset.")

@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['journal'] = df['journal'].fillna("Unknown")
    return df

df = load_data()

st.write("### Sample of the dataset:")
st.dataframe(df.head())

# Select year range
years = df['year'].dropna().astype(int)
min_year = int(years.min())
max_year = int(years.max())

year_range = st.slider("Select year range:", min_year, max_year, (min_year, max_year))

filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.write(f"### Showing results for {year_range[0]} - {year_range[1]}")

# Publications by year
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax)
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top journals
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax2)
ax2.set_title("Top 10 Journals")
st.pyplot(fig2)
