# import the required libraries
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.write("The metadata analysis overview")

meta_data = pd.read_csv("C:/Users/user/OneDrive/Documents/Cord_19_challenge/metadata_analysis/cleaned_metadata.csv")

st.write(meta_data.head())

st.write("Plot of number of publication in a year")

meta_data["Year_of_publication"] = pd.to_datetime(meta_data["publish_time"]).dt.year
year_counts = meta_data["Year_of_publication"].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(8,5))
ax.plot(year_counts.index, year_counts.values, marker='o', color="blue")
ax.set_xlabel("Year")
ax.set_ylabel("Count of Publications")
ax.grid(True)

st.pyplot(fig)

st.subheader("The top journal publications")

top_journals = meta_data['journal'].value_counts().reset_index()
top_journals.columns = ['journal', 'paper_count']

st.table(top_journals.head(10))
fig2, ax = plt.subplots(figsize=(10,6))
top_journals.plot(kind='bar', ax=ax, color="skyblue")

ax.set_xlabel("Journal")
ax.set_ylabel("Number of Publications")
ax.set_title("Top 10 Journals by Number of Publications")
ax.grid(axis="y", alpha=0.7)

plt.xticks(rotation=45, ha="right")

st.pyplot(fig2)

st.subheader("The most appearing word in the title")
from collections import Counter
import re
all_titles = " ".join(meta_data['title'].dropna())

all_titles = re.sub(r'[^a-zA-Z0-9\s]', '', all_titles).lower()

words = all_titles.split()
word_freq = Counter(words)

word_freq_df = pd.DataFrame(word_freq.most_common(10), columns=['word', 'count'])
st.table(word_freq_df)


from wordcloud import WordCloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
fig3, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis('off')
ax.set_title('Word Cloud of Most Frequent Words in Titles')

st.pyplot(fig3)
st.subheader("Distribution of paper counts by source")

fig4, ax = plt.subplots(figsize=(10, 6))

sns.countplot(
    data=meta_data,
    y='source_x',
    order=meta_data['source_x'].value_counts().index,
    ax=ax
)

ax.set_title('Distribution of Paper Counts by Source')
ax.set_xlabel('Number of Papers')
ax.set_ylabel('Source')

st.pyplot(fig4)

