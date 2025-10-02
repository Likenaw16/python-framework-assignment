# app.py - Streamlit CORD-19 Data Explorer

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import seaborn as sns

# -----------------------
# Load cleaned dataset
# -----------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_clean.csv", encoding="utf-8", low_memory=False)
    return df

df = load_data()

# -----------------------
# Streamlit layout
# -----------------------
st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# -----------------------
# Year selection slider
# -----------------------
min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.slider("Select publication year range", min_year, max_year, (2019, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# -----------------------
# Journal dropdown
# -----------------------
all_journals = sorted(filtered_df['journal'].dropna().unique())
selected_journal = st.selectbox("Select Journal (optional)", ["All"] + all_journals)
if selected_journal != "All":
    filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

# -----------------------
# Author search
# -----------------------
author_search = st.text_input("Search by Author (partial name)")
if author_search:
    filtered_df = filtered_df[filtered_df['authors'].str.contains(author_search, case=False, na=False)]

# -----------------------
# Show filtered table
# -----------------------
st.write(f"Number of papers in selection: {len(filtered_df)}")
st.subheader("Sample of Papers")
st.dataframe(filtered_df[['title', 'authors', 'journal', 'year']].head(20))

# -----------------------
# Top journals bar chart
# -----------------------
st.subheader("Top 10 Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# -----------------------
# Word cloud of titles
# -----------------------
st.subheader("Word Cloud of Paper Titles")
all_titles = ' '.join(filtered_df['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
fig2, ax2 = plt.subplots(figsize=(15,7))
ax2.imshow(wordcloud, interpolation='bilinear')
ax2.axis('off')
st.pyplot(fig2)

# -----------------------
# Publications over time
# -----------------------
st.subheader("Publications Over Time")
pub_counts = filtered_df.groupby('year').size()
fig3, ax3 = plt.subplots(figsize=(10,5))
sns.lineplot(x=pub_counts.index, y=pub_counts.values, marker='o', ax=ax3)
ax3.set_xlabel("Year")
ax3.set_ylabel("Number of Publications")
st.pyplot(fig3)
